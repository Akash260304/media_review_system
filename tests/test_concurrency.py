
import unittest
import uuid

from concurrent.futures import ThreadPoolExecutor

from services.user_service import (
    create_user,
    get_user_by_username
)

from services.media_service import add_media
from services.review_service import submit_review, get_reviews


class TestConcurrency(unittest.TestCase):

    def setUp(self):

        unique = uuid.uuid4().hex[:8]

        self.user_ids = []

        for i in range(10):

            username = f"concurrent_{unique}_{i}"

            create_user(username, "Password123!")

            user = get_user_by_username(username)

            self.user_ids.append(user["user_id"])

        self.media_id = add_media(
            f"Concurrency Movie {unique}",
            "movie",
            "Action"
        )

    def submit_test_review(self, user_id):

        return submit_review(
            user_id,
            self.media_id,
            5,
            "Concurrent test review"
        )

    def test_multiple_concurrent_reviews(self):

        with ThreadPoolExecutor(max_workers=10) as executor:

            results = list(
                executor.map(
                    self.submit_test_review,
                    self.user_ids
                )
            )

        self.assertEqual(len(results), 10)

        self.assertTrue(all(results))

        reviews = get_reviews(self.media_id)

        self.assertEqual(len(reviews), 10)


if __name__ == "__main__":
    unittest.main()
