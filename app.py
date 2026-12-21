# Self-Healed Secure Version
import sqlite3
def get_u(uid: str):
    with sqlite3.connect('a.db') as db:
        return db.execute('SELECT * FROM u WHERE id=?', (uid,)).fetchall()