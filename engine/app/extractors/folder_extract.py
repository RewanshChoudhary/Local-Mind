from typing import Protocol
class Extractor(Protocol):
    def can_extract()->bool:
        ...
    def extract():
        ...


