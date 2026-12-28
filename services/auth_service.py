import hashlib
import secrets
import logging
from datetime import datetime, timedelta, timezone
from database.db_manager import connection
from services.user_service import verify_password

logger = logging.getLogger(__name__)
SESSION_DURATION_HOURS = 12

def login(username, password):
    with connection() as conn:
        user = conn.execute("""
            SELECT user_id, username, password_hash
            FROM users WHERE username = ?
        """, (username,)).fetchone()

    if not user or not verify_password(password, user["password_hash"]):
        raise ValueError("Invalid username or password")

    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    expires_at = (
        datetime.now(timezone.utc) + timedelta(hours=SESSION_DURATION_HOURS)
    ).isoformat()

    with connection() as conn:
        conn.execute("""
            INSERT INTO sessions (user_id, token_hash, expires_at)
            VALUES (?, ?, ?)
        """, (user["user_id"], token_hash, expires_at))

    return token

def validate_session(token):
    if not token:
        return None
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    now = datetime.now(timezone.utc).isoformat()
    with connection() as conn:
        user = conn.execute("""
            SELECT u.user_id, u.username
            FROM sessions s JOIN users u ON s.user_id = u.user_id
            WHERE s.token_hash = ? AND s.expires_at > ?
        """, (token_hash, now)).fetchone()
        return dict(user) if user else None

def logout(token):
    if not token:
        return False
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    with connection() as conn:
        cursor = conn.execute("""
            DELETE FROM sessions WHERE token_hash = ?
        """, (token_hash,))
        return cursor.rowcount > 0