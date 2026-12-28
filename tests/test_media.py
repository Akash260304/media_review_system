import unittest
from services.media_service import add_media, list_media, search_media, get_top_rated

class TestMedia(unittest.TestCase):

    def test_add_media(self):
        media_id = add_media("Test Inception", "movie", "Sci-Fi")
        self.assertIsInstance(media_id, int)
        self.assertGreater(media_id, 0)

    def test_list_media(self):
        add_media("Test Dark", "web_show", "Thriller")
        results = list_media()
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)

    def test_search_media(self):
        add_media("Unique Search Movie", "movie", "Action")
        results = search_media("Unique Search Movie")
        self.assertGreater(len(results), 0)
        self.assertEqual(results[0]["title"], "Unique Search Movie")

    def test_top_rated_returns_list(self):
        results = get_top_rated()
        self.assertIsInstance(results, list)

if __name__ == "__main__":
    unittest.main()