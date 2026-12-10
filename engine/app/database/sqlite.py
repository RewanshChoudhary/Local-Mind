import sqlite3

def get_db_connection(db_name="app.db"):
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    return conn


def execute_query(query, params=()):
    with get_db_connection() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()