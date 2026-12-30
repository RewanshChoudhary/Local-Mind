"""LocalMind engine entry point."""


from contextlib import asynccontextmanager
import logging

from engine.app.database.sqlite import init_db
from fastapi import FastAPI


from engine.app.api import folder_ops, scan_ops


logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

@asynccontextmanager
async def lifespan(app:FastAPI):
    init_db()
    yield
app=FastAPI(lifespan=lifespan)



app.include_router(folder_ops.router)
app.include_router(scan_ops.router)
def main() -> None:
    """Run the LocalMind engine application."""
    print("LocalMind engine starting...")



if __name__ == "__main__":
    main()
