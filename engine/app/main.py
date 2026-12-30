"""LocalMind engine entry point."""


import logging

from fastapi import FastAPI


from engine.app.api import folder_ops, scan_ops


logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
app=FastAPI()
app.include_router(folder_ops.router)
app.include_router(scan_ops.router)
def main() -> None:
    """Run the LocalMind engine application."""
    print("LocalMind engine starting...")


if __name__ == "__main__":
    main()
