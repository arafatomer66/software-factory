"""The database schema."""
import sqlite3


def connect():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER, cents INTEGER, paid_at REAL)"
    )
    return conn
