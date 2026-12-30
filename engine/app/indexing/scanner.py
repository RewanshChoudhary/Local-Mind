import logging
import os
from collections.abc import Iterator
from pathlib import Path

from engine.app.database import sqlite


logger = logging.getLogger(__name__)

SUPPORTED_EXTENSIONS = frozenset({".pdf", ".txt", ".md", ".markdown", ".docx"})
EXCLUDED_DIRECTORIES = frozenset({
    ".git", ".hg", ".svn", ".cache", ".venv", "venv", "node_modules",
    "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
})


def discover_files(root: str | Path) -> Iterator[Path]:
    """Yield readable, supported files within a registered directory."""
    root_path = Path(root).expanduser().absolute()

    try:
        
        if any(parent.is_symlink() for parent in root_path.parents):
            logger.warning("Skipping directory with a symbolic link in its path: %s", root_path)
            return
    except OSError as exc:
        logger.warning("Cannot inspect root directory %s: %s", root_path, exc)
        return

    pending = [root_path]

    while pending:
        directory = pending.pop()

        try:
            if directory.is_symlink():
                continue

            with os.scandir(directory) as entries:
                for entry in entries:
                    try:
                        if entry.is_dir(follow_symlinks=False):
                            if entry.name.casefold() not in EXCLUDED_DIRECTORIES:
                                pending.append(Path(entry.path))
                        elif entry.is_file(follow_symlinks=False):
                            path = Path(entry.path)
                            if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
                                continue
                            if os.access(path, os.R_OK):
                                yield path
                            else:
                                logger.warning("Cannot read file: %s", path)
                    except OSError as exc:
                        logger.warning("Cannot inspect %s: %s", entry.path, exc)
        except OSError as exc:
            logger.warning("Cannot scan directory %s: %s", directory, exc)


def scan_registered_folders() -> Iterator[Path]:
    """Discover unique file paths across all active registered folders."""
    seen: set[Path] = set()

    for root in sqlite.get_registered_folder_paths():
        for path in discover_files(root):
            if path not in seen:
                seen.add(path)
                yield path
