import sqlite3
import time
import logging

from database.db_manager import connection
from services.cache_service import cache
from patterns.observer import ReviewSubject, NotificationObserver
from services.notification_service import NotificationService

logger = logging.getLogger(__name__)

review_subject = ReviewSubject()
notification_service = NotificationService()
review_subject.attach(NotificationObserver(notification_service))

def submit_review(user_id, media_id, rating, comment):
    if isinstance(rating, bool) or not isinstance(rating, int):
        raise ValueError("Rating must be an integer")

    if not 1 <= rating <= 5:
        raise ValueError("Rating must be between 1 and 5")
    if not comment.strip():
        raise ValueError("Review comment cannot be empty")

    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            with connection() as conn:
                conn.execute("""
                    INSERT INTO reviews (user_id, media_id, rating, comment)
                    VALUES (?, ?, ?, ?)
                """, (user_id, media_id, rating, comment))

            cache.delete(f"reviews:{media_id}")
            cache.delete(f"average_rating:{media_id}")
            try:
                review_subject.notify(media_id, user_id, rating)

            except Exception as error:
                logger.exception(
                    "Review was saved, but notification failed: %s",
                    error
                )
            return True

        except sqlite3.OperationalError as error:
            if "locked" not in str(error).lower():
                raise
            if attempt == max_attempts - 1:
                raise RuntimeError("Database is busy. Please try again.") from error
            time.sleep(0.2 * (attempt + 1))

        except sqlite3.IntegrityError as error:
            raise ValueError("Invalid user ID or media ID") from error

def get_reviews(media_id):
    cache_key = f"reviews:{media_id}"
    cached_data = cache.get(cache_key)
    if cached_data is not None:
        logger.debug("Reviews for media %s from Redis.", media_id)
        return cached_data

    logger.debug("Reviews for media %s from SQLite.", media_id)
    with connection() as conn:
        reviews = conn.execute("""
            SELECT r.review_id, u.username, r.rating, r.comment, r.created_at
            FROM reviews r
            JOIN users u ON r.user_id = u.user_id
            WHERE r.media_id = ?
            ORDER BY r.created_at DESC
        """, (media_id,)).fetchall()

    reviews = [dict(review) for review in reviews]
    cache.set(cache_key, reviews)
    return reviews

def get_average_rating(media_id):
    cache_key = f"average_rating:{media_id}"
    cached_data = cache.get(cache_key)
    if cached_data is not None:
        logger.debug("Average rating for media %s from Redis.", media_id)
        return cached_data

    logger.debug("Average rating for media %s from SQLite.", media_id)
    with connection() as conn:
        result = conn.execute("""
            SELECT COUNT(*) AS total_reviews, AVG(rating) AS average_rating
            FROM reviews WHERE media_id = ?
        """, (media_id,)).fetchone()

    result = dict(result)
    cache.set(cache_key, result)
    return result