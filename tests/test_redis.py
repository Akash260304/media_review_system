import unittest
import redis


class TestRedis(unittest.TestCase):

    def setUp(self):
        self.client = redis.Redis(
            host="localhost",
            port=6379,
            db=0,
            decode_responses=True
        )

    def test_redis_connection(self):
        self.assertTrue(self.client.ping())

    def test_set_and_get(self):
        self.client.set("test_key", "Hello Redis")
        self.assertEqual(
            self.client.get("test_key"),
            "Hello Redis"
        )
        self.client.delete("test_key")

    def test_delete(self):
        self.client.set("delete_key", "temporary")
        self.client.delete("delete_key")
        self.assertIsNone(self.client.get("delete_key"))


if __name__ == "__main__":
    unittest.main()