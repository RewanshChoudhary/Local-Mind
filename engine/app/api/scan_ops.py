from fastapi import APIRouter

from engine.app.indexing.scanner import scan_registered_folders


router = APIRouter(prefix="/api", tags=["indexing"])


@router.post("/scan")
def scan_folders():
    """Scan all active registered folders for supported files."""
    files = [str(path) for path in scan_registered_folders()]
    return {"count": len(files), "files": files}
