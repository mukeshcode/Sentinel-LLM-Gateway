# database.py
import os
from pymongo import AsyncMongoClient

client = AsyncMongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017"))
db = client["sentinel"]
models_collection = db["models"]

async def init_indexes():
    await models_collection.create_index("name", unique=True)
    await models_collection.create_index([("tier", 1), ("is_active", 1), ("priority", 1)])