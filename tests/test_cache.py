
import unittest
import uuid

from services.cache_service import cache


class TestCache(unittest.TestCase):

    def setUp(self):
        self.key = f"test:{uuid.uuid4().hex}"

    def tearDown(self):
        cache.delete(self.key)

    def test_cache_set_and_get(self):

        data = {
            "title": "Inception",
            "rating": 5
        }

        cache.set(self.key, data)

        result = cache.get(self.key)

        self.assertEqual(result, data)

    def test_cache_miss(self):

        result = cache.get(self.key)

        self.assertIsNone(result)

    def test_cache_delete(self):

        cache.set(self.key, "Test data")

        cache.delete(self.key)

        result = cache.get(self.key)

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
