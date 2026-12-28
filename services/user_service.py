import sqlite3
import hashlib
import secrets
import re

from database.db_manager import connection

def hash_password(password):
    salt = secrets.token_bytes(16)
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
    return f"{salt.hex()}${hashed.hex()}"

def verify_password(password, stored_hash):
    salt_hex, hash_hex = stored_hash.split("$")
    salt = bytes.fromhex(salt_hex)
    new_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
    return secrets.compare_digest(new_hash.hex(), hash_hex)

def validate_password_strength(password):
    """Ensure password meets minimum security requirements."""
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters long.")
    if not re.search(r'[A-Z]', password):
        raise ValueError("Password must contain at least one uppercase letter.")
    if not re.search(r'[a-z]', password):
        raise ValueError("Password must contain at least one lowercase letter.")
    if not re.search(r'[0-9]', password):
        raise ValueError("Password must contain at least one digit.")

def create_user(username, password):

    if not username or not username.strip():
        raise ValueError("Username cannot be empty.")

    if not password:
        raise ValueError("Password cannot be empty.")

    validate_password_strength(password)

    password_hash = hash_password(password)

    try:
        with connection() as conn:
            conn.execute("""
                INSERT INTO users (username, password_hash)
                VALUES (?, ?)
            """, (username.strip(), password_hash))
    except sqlite3.IntegrityError:
        raise ValueError("Username already exists")

    return True

def get_user_by_username(username):
    with connection() as conn:
        user = conn.execute("""
            SELECT user_id, username
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()
    return user