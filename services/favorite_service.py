
from database.db_manager import connection


def add_favorite(user_id, media_id):

    with connection() as conn:

        conn.execute("""
            INSERT OR IGNORE INTO favorites
            (user_id, media_id)
            VALUES (?, ?)
        """, (user_id, media_id))

    return True


def remove_favorite(user_id, media_id):

    with connection() as conn:

        cursor = conn.execute("""
            DELETE FROM favorites
            WHERE user_id = ?
            AND media_id = ?
        """, (user_id, media_id))

        return cursor.rowcount > 0
