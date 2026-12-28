import redis

client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

print("Connection:", client.ping())

client.set("project", "Media Review System")

print("Stored value:", client.get("project"))