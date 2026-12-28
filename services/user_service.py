
import sqlite3
import hashlib
import secrets

from database.db_manager import connection


def hash_password(password):

    salt = secrets.token_bytes(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200_000
    )

    return f"{salt.hex()}${hashed.hex()}"


def verify_password(password, stored_hash):

    salt_hex, hash_hex = stored_hash.split("$")

    salt = bytes.fromhex(salt_hex)

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200_000
    )

    return secrets.compare_digest(new_hash.hex(), hash_hex)


def create_user(username, password):

    if not username.strip() or not password:
        raise ValueError("Username and password are required")

    password_hash = hash_password(password)

    try:
        with connection() as conn:

            conn.execute("""
                INSERT INTO users (username, password_hash)
                VALUES (?, ?)
            """, (username, password_hash))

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
