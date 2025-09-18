import sqlite3

with sqlite3.connect("database.db") as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            amount REAL,
            time INTEGER,
            category TEXT,
            is_fraud TEXT
        )
    """)

print("✅ Tables created successfully.")
