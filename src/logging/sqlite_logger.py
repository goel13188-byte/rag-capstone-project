
import sqlite3, datetime

conn = sqlite3.connect("logs.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT,
    confidence REAL,
    timestamp TEXT
)
""")

def log(question, answer, confidence):
    cursor.execute(
        "INSERT INTO logs VALUES (NULL, ?, ?, ?, ?)",
        (question, answer, confidence, str(datetime.datetime.now()))
    )
    conn.commit()
