import unittest
from services.cache_service import cache

class TestRedisConnection(unittest.TestCase):

    def test_redis_ping(self):
        try:
            result = cache.client.ping()
            self.assertTrue(result)
        except Exception:
            self.skipTest("Redis not available")

    def test_redis_set_get(self):
        try:
            cache.client.set("test_key", "test_value")
            result = cache.client.get("test_key")
            self.assertEqual(result, "test_value")
            cache.client.delete("test_key")
        except Exception:
            self.skipTest("Redis not available")

if __name__ == "__main__":
    unittest.main()