from pathlib import Path
import markdown
from engine.app.extractors.base import BaseExtractor, ExtractedDocument


class MarkdownExtractor(BaseExtractor):
    """ Extractor for markdown .md etc"""
    
    def extract(self, path:str | Path)->ExtractedDocument:
        with open(path,"utf-8") as file:
            content=file.read()
            html=markdown.markdown(content)
            soup=BeautifulSoup(html,"html_parser")
            text=soup.get_text()
            
            
            