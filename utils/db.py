import sqlite3
from datetime import datetime
import sqlite3

DB_PATH = "violations.db"


# --------------------------------------------------
# Create table if not exists
# --------------------------------------------------

def initialize_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS violations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plate_number TEXT,
            image_path TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()
    print("[DB] Database initialized.")


# --------------------------------------------------
# Insert a new violation record
# --------------------------------------------------

def insert_violation(plate_number, image_path):
    """
    Inserts a new violation event into the database.
    plate_number: Detected license plate number
    image_path: Saved image file path
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO violations (plate_number, image_path, timestamp)
        VALUES (?, ?, ?)
    """, (plate_number, image_path, timestamp))

    conn.commit()
    conn.close()

    print(f"[DB] Added → Plate: {plate_number}, Image: {image_path}, Time: {timestamp}")


def add_violation(plate):
    conn = sqlite3.connect("violations.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS violations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        plate TEXT,
        fine INTEGER
    )
    """)

    cursor.execute("INSERT INTO violations (plate, fine) VALUES (?, ?)", (plate, 5000))

    conn.commit()
    conn.close()