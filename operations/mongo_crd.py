import os
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGO_URL"))
collection = client["homework_db"]["records"]

def create(record):
    collection.insert_one(record.model_dump())
    return {"status": "success", "db": "mongo", "operation": "create"}

def read(item_id):
    res = collection.find_one({"id": item_id}, {"_id": 0})
    return res if res else {}

def update(record):
    collection.update_one({"id": record.id}, {"$set": {"name": record.name, "data": record.data}})
    return {"status": "success", "db": "mongo", "operation": "update"}

def delete(item_id):
    collection.delete_one({"id": item_id})
    return {"status": "success", "db": "mongo", "operation": "delete"}