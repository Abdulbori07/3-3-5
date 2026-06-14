import sqlite3

conn = sqlite3.connect("gamevault.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS games (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    genre TEXT,
    year INTEGER,
    rating REAL,
    status TEXT,
    platform TEXT
)
""")

conn.commit()


def add_game(title, genre, year, rating, status, platform):
    cursor.execute("""
    INSERT INTO games
    (title, genre, year, rating, status, platform)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (title, genre, year, rating, status, platform))

    conn.commit()


def get_games():
    cursor.execute("SELECT * FROM games")
    return cursor.fetchall()