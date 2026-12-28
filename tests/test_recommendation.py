
import unittest

from services.recommendation_service import recommend_media


class TestRecommendation(unittest.TestCase):

    def test_recommendation_returns_list(self):

        results = recommend_media(1)

        self.assertIsInstance(results, list)

    def test_recommendation_limit(self):

        results = recommend_media(1, limit=3)

        self.assertLessEqual(len(results), 3)

    def test_recommendation_structure(self):

        results = recommend_media(1)

        if results:
            media = results[0]

            self.assertIn("media_id", media)
            self.assertIn("title", media)
            self.assertIn("genre", media)
            self.assertIn("average_rating", media)


if __name__ == "__main__":
    unittest.main()
