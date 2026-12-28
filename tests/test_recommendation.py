import unittest
import uuid

from services.user_service import create_user, get_user_by_username
from services.media_service import add_media
from services.review_service import submit_review
from services.favorite_service import add_favorite
from services.recommendation_service import recommend_media

class TestRecommendation(unittest.TestCase):

    def setUp(self):
        unique = uuid.uuid4().hex[:8]
        create_user(f"rec_user_{unique}", "Password123!")
        user = get_user_by_username(f"rec_user_{unique}")
        self.user_id = user["user_id"]

    def test_recommendation_returns_list(self):
        results = recommend_media(self.user_id)
        self.assertIsInstance(results, list)

    def test_recommendation_limit(self):
        results = recommend_media(self.user_id, limit=3)
        self.assertLessEqual(len(results), 3)

    def test_recommendation_structure(self):
        results = recommend_media(self.user_id)
        if results:
            media = results[0]
            self.assertIn("media_id", media)
            self.assertIn("title", media)
            self.assertIn("genre", media)
            self.assertIn("average_rating", media)

if __name__ == "__main__":
    unittest.main()