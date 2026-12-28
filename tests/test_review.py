import os
import uuid
import unittest
import tempfile

from services.review_service import submit_review

class TestReview(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls._temp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        cls._temp.close()
        os.environ["MEDIA_DB_PATH"] = cls._temp.name

        from database.db_manager import initialize_database
        initialize_database()

        from services.user_service import create_user
        from services.user_service import get_user_by_username
        from services.media_service import add_media

        unique = uuid.uuid4().hex[:8]
        create_user(f"review_tester_{unique}", "TestPass123!")
        user = get_user_by_username(f"review_tester_{unique}")
        cls.user_id = user["user_id"]
        cls.media_id = add_media(f"Test Movie {unique}", "movie", "Action")

    @classmethod
    def tearDownClass(cls):
        os.remove(cls._temp.name)
        if "MEDIA_DB_PATH" in os.environ:
            del os.environ["MEDIA_DB_PATH"]

    def test_invalid_rating_zero(self):
        with self.assertRaises(ValueError):
            submit_review(self.user_id, self.media_id, 0, "Bad rating")

    def test_invalid_rating_above_five(self):
        with self.assertRaises(ValueError):
            submit_review(self.user_id, self.media_id, 6, "Bad rating")

    def test_empty_comment(self):
        with self.assertRaises(ValueError):
            submit_review(self.user_id, self.media_id, 5, "")

    def test_invalid_rating_string(self):
        with self.assertRaises(ValueError):
            submit_review(self.user_id, self.media_id, "five", "Good movie")

    def test_valid_review(self):
        result = submit_review(
            self.user_id, self.media_id, 5, "Excellent movie"
        )
        self.assertTrue(result)

if __name__ == "__main__":
    unittest.main()