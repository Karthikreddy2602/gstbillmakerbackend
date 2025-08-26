from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI") or "mongodb://admin:admin123@localhost:27017/?authSource=admin"
DB_NAME = os.getenv("DB_NAME") or "gstbillmaker"
client = MongoClient(MONGO_URI)
db = client[DB_NAME]