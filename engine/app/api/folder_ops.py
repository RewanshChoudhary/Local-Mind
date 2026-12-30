
import logging
import os
from pathlib import Path

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from engine.app.database import sqlite


class Folder(BaseModel):
    name: str
    path: str


router = APIRouter(prefix="/api", tags=["folders"])
logger = logging.getLogger(__name__)


@router.post("/folders", status_code=status.HTTP_201_CREATED)
def register_folder(folder: Folder):
    """Registers a new folder inside the SQLite database."""

    if not folder.path.strip():
        raise HTTPException(
            status_code=400,
            detail="Folder path cannot be empty"
        )

    try:
        normalized_path = Path(folder.path).expanduser().resolve(
            strict=True
        )

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Directory does not exist"
        )

    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    except (OSError, RuntimeError, ValueError):
        raise HTTPException(
            status_code=400,
            detail="Invalid folder path"
        )

    if not normalized_path.is_dir():
        raise HTTPException(
            status_code=400,
            detail="Provided path is not a directory"
        )

    if not os.access(normalized_path, os.R_OK | os.X_OK):
        logger.warning("Directory access denied")

        raise HTTPException(
            status_code=403,
            detail="Directory is not accessible"
        )

    path = str(normalized_path)

    query = "SELECT id FROM Folders WHERE path = ?"
    existing = sqlite.execute_query(query, (path,))

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Folder is already registered"
        )

    query = "INSERT INTO Folders (name, path) VALUES (?, ?)"
    sqlite.execute_query(query, (folder.name, path))

    logger.info("New folder registered successfully")

    return {
        "message": "Folder registered successfully",
        "name": folder.name,
        "path": path
    }


@router.get("/folders", status_code=status.HTTP_200_OK)
def get_folders():
    query = "SELECT * FROM Folders"
    return sqlite.execute_query(query)


@router.get("/folders/{id}")
def get_folder_by_id(id: int):
    query = "SELECT * FROM Folders WHERE id = ?"
    result = sqlite.execute_query(query, (id,))

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Folder not found"
        )

    return result

@router.delete("/folders/{id}")
def delete_folder(id : int):
    query="Delete from folder where id = ? "
    deleted=sqlite.execute_writes(
        "Delete from folders where id = ? "
        ,(id,)
    )
    if(deleted==0):
        raise HTTPException(status_code=404,detail="Folder not found")
    
    
    