from database.db_manager import connection


def recommend_media(user_id, limit=5):

    with connection() as conn:

        recommendations = conn.execute("""

            WITH preferred_genres AS (

                SELECT m.genre
                FROM media m
                JOIN favorites f
                    ON m.media_id = f.media_id
                WHERE f.user_id = ?

                UNION

                SELECT m.genre
                FROM media m
                JOIN reviews r
                    ON m.media_id = r.media_id
                WHERE r.user_id = ?
                AND r.rating >= 4

            )

            SELECT
                m.media_id,
                m.title,
                m.media_type,
                m.genre,

                ROUND(AVG(r.rating), 2) AS average_rating,

                COUNT(r.review_id) AS total_reviews

            FROM media m

            LEFT JOIN reviews r
                ON m.media_id = r.media_id

            WHERE m.genre IN (
                SELECT genre FROM preferred_genres
            )

            AND m.media_id NOT IN (

                SELECT media_id
                FROM reviews
                WHERE user_id = ?

            )

            GROUP BY m.media_id

            ORDER BY
                average_rating DESC,
                total_reviews DESC

            LIMIT ?

        """, (user_id, user_id, user_id, limit)).fetchall()

    return [dict(item) for item in recommendations]