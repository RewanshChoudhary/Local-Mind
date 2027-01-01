from abc import ABC, abstractmethod
from pathlib import Path
from typing import ClassVar

from pydantic import BaseModel

from engine.app.exception.define import AppError


class ExtractionError(AppError):
    """Base error for document text extraction failures."""


class UnsupportedFileTypeError(ExtractionError):
    """Raised when no registered extractor supports a file extension."""


class DecodingError(ExtractionError):
    """Raised when file bytes cannot be decoded safely into text."""


class ExtractedDocument(BaseModel):
    path: str
    text: str
    encoding: str | None = None
    is_empty: bool


class BaseExtractor(ABC):
    """Common interface implemented by all file-type extractors."""

    supported_extensions: ClassVar[frozenset[str]]

    def can_extract(self, path: str | Path) -> bool:
        """Return True if this extractor handles the file's extension."""
        return Path(path).suffix.lower() in self.supported_extensions

    @abstractmethod
    def extract(self, path: str | Path) -> ExtractedDocument:
        """Extract text content from the given file path."""