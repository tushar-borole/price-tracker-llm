import sqlite3
from typing import List, Optional

DB_PATH = 'db.sqlite3'

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS watches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            type TEXT NOT NULL,
            interval TEXT NOT NULL,
            selector TEXT,
            keyword TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            watch_id INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            result TEXT,
            FOREIGN KEY(watch_id) REFERENCES watches(id)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            watch_id INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            status TEXT,
            details TEXT,
            FOREIGN KEY(watch_id) REFERENCES watches(id)
        )
    ''')
    conn.commit()
    conn.close()

def add_watch(url: str, type_: str, interval: str, selector: Optional[str], keyword: Optional[str]) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO watches (url, type, interval, selector, keyword)
        VALUES (?, ?, ?, ?, ?)
    ''', (url, type_, interval, selector, keyword))
    conn.commit()
    watch_id = cursor.lastrowid
    conn.close()
    return watch_id

def get_watches() -> List[dict]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM watches')
    rows = cursor.fetchall()
    conn.close()
    return [dict(zip(['id', 'url', 'type', 'interval', 'selector', 'keyword'], row)) for row in rows]

def delete_watch(watch_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM watches WHERE id = ?', (watch_id,))
    conn.commit()
    conn.close()
