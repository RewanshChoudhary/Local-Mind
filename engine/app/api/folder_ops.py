from fastapi import APIRouter, FastAPI,status
from pydantic import BaseModel

from engine.app.database import sqlite


class Folder(BaseModel):
    name:str
    path:str


router=APIRouter(prefix="/api",tags=["folders"])



@router.post("/register/folder",status_code=status.HTTP_201_CREATED)
def register_folder(folder:Folder):
    """Registers a new folder inside the sqlite db"""
    
    query="INSERT INTO Folders (name,path) VALUES (?,?)"
    return sqlite.execute_query(query,(folder.name,folder.path))
    

    


