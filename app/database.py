
import os
import sqlite3
from pathlib import Path

DB_PATH = Path(
    os.getenv("UPTIMEDOC_DB", "uptimedoc.db")
)

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS websites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            status TEXT DEFAULT 'PENDING',
            response_time REAL DEFAULT 0,
            last_checked TEXT
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website_id INTEGER NOT NULL,
            status TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (website_id) REFERENCES websites(id)
        )
    """)

    conn.commit()
    conn.close()


def get_all_websites():
    conn = get_connection()

    websites = conn.execute(
        "SELECT * FROM websites ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return [dict(website) for website in websites]

