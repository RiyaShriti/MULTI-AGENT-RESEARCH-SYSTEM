import sqlite3
from datetime import datetime

DB_NAME = "research_history.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS research_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            report TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_research(topic, report):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO research_history (topic, report, created_at)
        VALUES (?, ?, ?)
        """,
        (topic, report, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, topic, report, created_at
        FROM research_history
        ORDER BY id DESC
    """)

    history = cursor.fetchall()

    conn.close()

    return history


def delete_research(research_id):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM research_history WHERE id = ?",
        (research_id,)
    )

    conn.commit()
    conn.close()