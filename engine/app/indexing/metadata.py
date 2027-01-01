import mimetypes
import os
from pathlib import Path
import hashlib
from pathlib import Path
 # 64 KiB
CHUNK_SIZE = 65_536 
from pydantic import BaseModel, Field

from engine.app.indexing.scanner import scan_registered_folders


class File_metadata(BaseModel):
    path:str
    file_name :str
    extension:str
    mime_type:str
    size_bytes : bytes
    modified_at_ns:int 
    content_hash:str


def get_file_metadata():
    for path in scan_registered_folders():
        def collect_metadata(path)-> File_metadata:
            path_obj = Path(path)
            stats = path_obj.stat() 

            file_details = File_metadata(
                path=str(path_obj),
                file_name=path_obj.name,
                extension=path_obj.suffix,
                mime_type=mimetypes.guess_type(path_obj)[0],
                size_bytes=stats.st_size,
                modified_at_ns=stats.st_mtime_ns,
                content_hash=compute_content_hash(path_obj))
            return  file_details
        
              


        metadata=collect_metadata(path)
        return metadata




def compute_content_hash(path: Path, chunk_size: int = CHUNK_SIZE) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as file:
        while chunk := file.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()        
    
    
    
    