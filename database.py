import sqlite3

connection = sqlite3.connect("attendance.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    time TEXT
)
""")

connection.commit()
connection.close()

print("Database Created Successfully!")