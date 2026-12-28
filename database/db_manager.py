import sqlite3
import logging
import os
from pathlib import Path
from contextlib import contextmanager

logger = logging.getLogger(__name__)

DB_PATH = Path(
    os.environ.get(
        "MEDIA_DB_PATH",
        Path(__file__).resolve().parent.parent / "media_reviews.db"
    )
)

def get_connection():
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 30000")
    return conn

@contextmanager
def connection():
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def initialize_database():
    conn = get_connection()
    try:
        conn.execute("PRAGMA journal_mode = WAL")
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS media (
            media_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            media_type TEXT NOT NULL
                CHECK(media_type IN ('movie', 'web_show', 'song')),
            genre TEXT,
            release_year INTEGER,
            artist TEXT,
            seasons INTEGER
        );

        CREATE TABLE IF NOT EXISTS reviews (
            review_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            media_id INTEGER NOT NULL,
            rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
            comment TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id),
            FOREIGN KEY(media_id) REFERENCES media(media_id)
        );

        CREATE TABLE IF NOT EXISTS favorites (
            user_id INTEGER NOT NULL,
            media_id INTEGER NOT NULL,
            PRIMARY KEY(user_id, media_id),
            FOREIGN KEY(user_id) REFERENCES users(user_id),
            FOREIGN KEY(media_id) REFERENCES media(media_id)
        );

        CREATE TABLE IF NOT EXISTS notifications (
            notification_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            media_id INTEGER NOT NULL,
            message TEXT NOT NULL,
            is_read INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id),
            FOREIGN KEY(media_id) REFERENCES media(media_id)
        );

        CREATE TABLE IF NOT EXISTS sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token_hash TEXT UNIQUE NOT NULL,
            expires_at TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
                ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_reviews_media
        ON reviews(media_id);

        CREATE INDEX IF NOT EXISTS idx_reviews_user
        ON reviews(user_id);

        CREATE INDEX IF NOT EXISTS idx_sessions_token
        ON sessions(token_hash);
        """)
        conn.commit()
        logger.info("Database initialized successfully.")
    finally:
        conn.close()

def cleanup_expired_sessions():
    """Remove expired sessions from the database."""
    from datetime import datetime, timezone
    with connection() as conn:
        cursor = conn.execute("""
            DELETE FROM sessions
            WHERE expires_at < ?
        """, (datetime.now(timezone.utc).isoformat(),))
        deleted = cursor.rowcount
        if deleted:
            logger.info("Cleaned up %d expired session(s).", deleted)

if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully!")