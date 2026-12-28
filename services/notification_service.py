
from database.db_manager import connection


class NotificationService:

    def notify_favorite_users(
        self,
        media_id,
        reviewer_id,
        rating
    ):

        with connection() as conn:

            users = conn.execute("""
                SELECT user_id
                FROM favorites
                WHERE media_id = ?
                AND user_id != ?
            """, (media_id, reviewer_id)).fetchall()

            for user in users:

                conn.execute("""
                    INSERT INTO notifications
                    (user_id, media_id, message)
                    VALUES (?, ?, ?)
                """, (
                    user["user_id"],
                    media_id,
                    f"A new {rating}-star review was submitted for your favourite media."
                ))

    def get_notifications(self, user_id):

        with connection() as conn:

            notifications = conn.execute("""
                SELECT
                    notification_id,
                    media_id,
                    message,
                    is_read,
                    created_at
                FROM notifications
                WHERE user_id = ?
                ORDER BY created_at DESC
            """, (user_id,)).fetchall()

        return [dict(n) for n in notifications]

    def mark_as_read(self, notification_id, user_id):

        with connection() as conn:

            cursor = conn.execute("""
                UPDATE notifications
                SET is_read = 1
                WHERE notification_id = ?
                AND user_id = ?
            """, (notification_id, user_id))

            return cursor.rowcount > 0
