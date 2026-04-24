import sqlite3

def get_connection():
    return sqlite3.connect("insta.db")

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS insta(
        username VARCHAR PRIMARY KEY,
        password VARCHAR
    )
    """)

    conn.commit()
    conn.close()
