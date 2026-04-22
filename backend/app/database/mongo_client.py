from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongodb:27017")
DB_NAME = "ffe_chess"

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

chunks_collection = db["chunks"]