from fastapi import APIRouter, FastAPI,status
from pydantic import BaseModel

from engine.app.database import sqlite


class Folder(BaseModel):
    name:str
    path:str


router=APIRouter(prefix="/api",tags=["folders"])



@router.post("/folders",status_code=status.HTTP_201_CREATED)
def register_folder(folder:Folder):
    """Registers a new folder inside the sqlite db"""
    
    query="INSERT INTO Folders (name,path) VALUES (?,?)"
    return sqlite.execute_query(query,(folder.name,folder.path))


@router.get("/folders",status_code=status.HTTP_200_OK)
def get_folder():
    query="Select * from folders"
    return sqlite.execute_query(query)


@router.get("/folders/{id}")
def get_folder_by_id(id :str):
    query= "Select * from folders where id=?"

    return sqlite.execute_query(query,(id))

    

    


