import sqlite3
import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env")

DB_PATH = os.getenv("DB_PATH", str(PROJECT_ROOT / "local.db"))

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def execute_query(query, params=()):
    with get_db_connection() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()


def get_registered_folder_paths() -> list[str]:
    rows = execute_query("SELECT path FROM Folders WHERE is_active = TRUE")
    return [row["path"] for row in rows]
