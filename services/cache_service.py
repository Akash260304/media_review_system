import os
import redis
import json
import logging

logger = logging.getLogger(__name__)

class CacheService:

    def __init__(self):
        self.client = redis.Redis(
            host=os.environ.get("REDIS_HOST", "localhost"),
            port=int(os.environ.get("REDIS_PORT", 6379)),
            db=int(os.environ.get("REDIS_DB", 0)),
            decode_responses=True,
            socket_connect_timeout=2
        )

    def get(self, key):
        try:
            data = self.client.get(key)
            if data:
                return json.loads(data)
        except redis.RedisError:
            logger.warning("Redis unavailable for GET '%s'.", key)
        return None

    def set(self, key, value, expiry=300):
        try:
            self.client.setex(key, expiry, json.dumps(value))
        except redis.RedisError:
            logger.warning("Redis unavailable for SET '%s'.", key)

    def delete(self, key):
        try:
            self.client.delete(key)
        except redis.RedisError:
            logger.warning("Redis unavailable for DELETE '%s'.", key)

cache = CacheService()