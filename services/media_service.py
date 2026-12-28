from database.db_manager import connection
from patterns.media_factory import MediaFactory

def add_media(title, media_type, genre, **kwargs):
    media = MediaFactory.create_media(
        media_type, title=title, genre=genre, **kwargs
    )
    with connection() as conn:
        cursor = conn.execute("""
            INSERT INTO media (title, media_type, genre)
            VALUES (?, ?, ?)
        """, (media.title, media_type, media.genre))
        return cursor.lastrowid

def list_media(limit=50, offset=0):
    with connection() as conn:
        return conn.execute("""
            SELECT * FROM media
            ORDER BY media_id
            LIMIT ? OFFSET ?
        """, (limit, offset)).fetchall()

def search_media(title):
    safe = title.replace('%', r'\%').replace('_', r'\_')
    with connection() as conn:
        return conn.execute("""
            SELECT * FROM media
            WHERE title LIKE ? ESCAPE '\\'
            ORDER BY title
        """, (f"%{safe}%",)).fetchall()

def get_top_rated(limit=5):
    with connection() as conn:
        results = conn.execute("""
            SELECT
                m.media_id, m.title, m.media_type, m.genre,
                ROUND(AVG(r.rating), 2) AS average_rating,
                COUNT(r.review_id) AS total_reviews
            FROM media m
            JOIN reviews r ON m.media_id = r.media_id
            GROUP BY m.media_id
            HAVING COUNT(r.review_id) >= 1
            ORDER BY AVG(r.rating) DESC, COUNT(r.review_id) DESC
            LIMIT ?
        """, (limit,)).fetchall()
    return [dict(row) for row in results]