import mimetypes
import os
from pathlib import Path

from pydantic import BaseModel, Field

from engine.app.indexing.scanner import scan_registered_folders


class file_metadata(BaseModel):
    path:str
    file_name :str
    extension:str
    mime_type:str
    size_bytes : bytes
    modified_at_ns:int 
    content_hash:str


def get_file_metadata():
    for path in scan_registered_folders():
        def collect_metadata(path):
            file_name=Path(path).name
            extension=Path(path).suffix
            mime_type=mimetypes.guess_type(file_name)
            path_extended=Path(path)
            size_bytes=os.path.getsize()
            

        metadata=collect_metadata(path)
        
    
    
    
    