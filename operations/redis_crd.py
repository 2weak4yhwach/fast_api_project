import os
import redis

client = redis.from_url(os.getenv("REDIS_URL"), decode_responses=True)

def create(record):
    client.hset(f"record:{record.id}", mapping={"name": record.name, "data": record.data})
    return {"status": "success", "db": "redis", "operation": "create"}

def read(item_id):
    res = client.hgetall(f"record:{item_id}")
    return res if res else {}

def update(record):
    if client.exists(f"record:{record.id}"):
        client.hset(f"record:{record.id}", mapping={"name": record.name, "data": record.data})
        return {"status": "success", "db": "redis", "operation": "update"}
    return {"error": "Not found"}

def delete(item_id):
    client.delete(f"record:{item_id}")
    return {"status": "success", "db": "redis", "operation": "delete"}