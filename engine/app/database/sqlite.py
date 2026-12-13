import sqlite3
import dotenv
import os



dotenv.load_dotenv()

DB_PATH=os.getenv("DB_PATH")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def execute_query(query, params=()):
    with get_db_connection() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()