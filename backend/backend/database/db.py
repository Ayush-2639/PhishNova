from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["ai_security_detector"]

history_collection = db["scan_history"]