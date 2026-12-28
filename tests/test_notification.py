
import unittest
import uuid

from services.user_service import create_user
from services.media_service import add_media
from services.favorite_service import add_favorite
from services.review_service import submit_review
from services.notification_service import NotificationService


class TestNotification(unittest.TestCase):

    def setUp(self):

        unique = uuid.uuid4().hex[:8]

        self.favorite_user = create_user(
            f"favorite_{unique}",
            "Password123!"
        )

        self.reviewer = create_user(
            f"reviewer_{unique}",
            "Password123!"
        )

        from services.user_service import get_user_by_username

        self.favorite_user_id = get_user_by_username(
            f"favorite_{unique}"
        )["user_id"]

        self.reviewer_id = get_user_by_username(
            f"reviewer_{unique}"
        )["user_id"]

        self.media_id = add_media(
            f"Test Movie {unique}",
            "movie",
            "Sci-Fi"
        )

        self.service = NotificationService()

    def test_notification_creation(self):

        add_favorite(
            self.favorite_user_id,
            self.media_id
        )

        submit_review(
            self.reviewer_id,
            self.media_id,
            5,
            "Excellent movie!"
        )

        notifications = self.service.get_notifications(
            self.favorite_user_id
        )

        self.assertGreater(len(notifications), 0)

        self.assertIn(
            "5-star review",
            notifications[0]["message"]
        )

    def test_notification_mark_as_read(self):

        add_favorite(
            self.favorite_user_id,
            self.media_id
        )

        submit_review(
            self.reviewer_id,
            self.media_id,
            4,
            "Very good movie!"
        )

        notifications = self.service.get_notifications(
            self.favorite_user_id
        )

        notification_id = notifications[0]["notification_id"]

        result = self.service.mark_as_read(
            notification_id,
            self.favorite_user_id
        )

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
