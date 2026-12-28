
import unittest
from services.review_service import submit_review


class TestReview(unittest.TestCase):

    # Test rating below the allowed range
    def test_invalid_rating_zero(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, 0, "Bad rating")

    # Test rating above the allowed range
    def test_invalid_rating_above_five(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, 6, "Bad rating")

    # Test empty comment
    def test_empty_comment(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, 5, "")

    # Test invalid rating data type
    def test_valid_rating_format(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, "five", "Good movie")

    # Test valid review submission
    def test_valid_review(self):

        result = submit_review(
            1,
            1,
            5,
            "Excellent movie"
        )

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
