import sqlite3, os

# Intentionally Vulnerable Demo Target for CodeSentinel AI Judges
API_SECRET = "demo_exposed_token_1234567890"

def fetch_user_record(user_id):
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return conn.execute(query).fetchall()
