import redis
import json


class CacheService:

    def __init__(self):

        self.client = redis.Redis(
            host="localhost",
            port=6379,
            db=0,
            decode_responses=True,
            socket_connect_timeout=2
        )

    def get(self, key):

        try:
            data = self.client.get(key)

            if data:
                return json.loads(data)

        except redis.RedisError:
            print("Redis unavailable. Reading from database.")

        return None

    def set(self, key, value, expiry=300):

        try:
            self.client.setex(
                key,
                expiry,
                json.dumps(value)
            )

        except redis.RedisError:
            print("Redis unavailable. Skipping cache.")

    def delete(self, key):

        try:
            self.client.delete(key)

        except redis.RedisError:
            print("Redis unavailable. Cache invalidation skipped.")


cache = CacheService()