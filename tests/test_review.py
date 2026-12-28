
import unittest
from services.review_service import submit_review


class TestReview(unittest.TestCase):

    def test_invalid_rating_zero(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, 0, "Bad rating")

    def test_invalid_rating_above_five(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, 6, "Bad rating")

    def test_empty_comment(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, 5, "")

    def test_valid_rating_format(self):

        with self.assertRaises(ValueError):
            submit_review(1, 1, "five", "Good movie")


if __name__ == "__main__":
    unittest.main()
