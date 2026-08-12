import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "farmfriend.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS farmers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            language TEXT DEFAULT 'English',
            location TEXT,
            farm_size REAL,
            primary_crop TEXT
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS farms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farmer_id INTEGER NOT NULL,
            farm_name TEXT,
            location TEXT NOT NULL,
            area REAL NOT NULL,
            soil_type TEXT,
            irrigation_type TEXT,
            primary_crop TEXT,
            FOREIGN KEY (farmer_id) REFERENCES farmers(id)
        )
    """)

    connection.commit()
    connection.close()