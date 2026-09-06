import sqlite3

def connect():
    return sqlite3.connect(
        "data/crime.db"
    )

def create_table():

    conn = connect()

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS crimes(
        id INTEGER,
        date TEXT,
        crime_type TEXT,
        description TEXT,
        location TEXT,
        arrest INTEGER,
        district INTEGER,
        latitude REAL,
        longitude REAL
    )
    """)

    conn.commit()
    conn.close()