from contextlib import closing
import sqlite3
import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env")

DB_PATH = os.getenv("DB_PATH", str(PROJECT_ROOT / "local.db"))


def init_db()->None:
    schema=Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    
    with closing(get_db_connection()) as conn:
        conn.executescript(schema)
        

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
def execute_writes(query,params=())->int:
    with closing(get_db_connection) as conn:
        with conn:
            
            cursor= conn.execute(query,params)
            return cursor.rowcount
        