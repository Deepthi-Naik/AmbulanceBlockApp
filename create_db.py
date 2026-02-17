import sqlite3

conn = sqlite3.connect("violations.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS violations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    plate TEXT,
    timestamp TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")
