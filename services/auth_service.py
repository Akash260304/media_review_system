
import hashlib
import secrets
import sqlite3

from datetime import datetime, timedelta, timezone

from database.db_manager import get_connection
from services.user_service import verify_password


SESSION_DURATION_HOURS = 12


def login(username, password):

    conn = get_connection()

    try:
        user = conn.execute("""
            SELECT user_id, username, password_hash
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()

    finally:
        conn.close()

    if not user or not verify_password(password, user["password_hash"]):
        raise ValueError("Invalid username or password")

    # Generate a secure random session token
    token = secrets.token_urlsafe(32)

    # Store only the hash of the token in SQLite
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    expires_at = (
        datetime.now(timezone.utc)
        + timedelta(hours=SESSION_DURATION_HOURS)
    ).isoformat()

    conn = get_connection()

    try:
        conn.execute("""
            INSERT INTO sessions (user_id, token_hash, expires_at)
            VALUES (?, ?, ?)
        """, (user["user_id"], token_hash, expires_at))

        conn.commit()

    finally:
        conn.close()

    return token


def validate_session(token):

    if not token:
        return None

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    now = datetime.now(timezone.utc).isoformat()

    conn = get_connection()

    try:
        user = conn.execute("""
            SELECT
                u.user_id,
                u.username
            FROM sessions s
            JOIN users u ON s.user_id = u.user_id
            WHERE s.token_hash = ?
            AND s.expires_at > ?
        """, (token_hash, now)).fetchone()

        return dict(user) if user else None

    finally:
        conn.close()


def logout(token):

    if not token:
        return False

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    conn = get_connection()

    try:
        cursor = conn.execute("""
            DELETE FROM sessions
            WHERE token_hash = ?
        """, (token_hash,))

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()
