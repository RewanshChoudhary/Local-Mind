from pathlib import Path
from typing import ClassVar

from engine.app.extractors.base import BaseExtractor, ExtractedDocument


class TextExtractor(BaseExtractor):
    """Extractor for basic .txt files"""
    
    supported_extensions: ClassVar[frozenset[str]]=frozenset({".txt"})
    
    def extract(self,path:str |Path) ->ExtractedDocument:
        with open(path,"r",encoding="utf-8") as file:
            content=file.read()
            
            if content=="":
                return ExtractedDocument(is_empty=True)
            return ExtractedDocument(
                path=str(path),text=content,
                is_empty=False
            )
            
        
        
    