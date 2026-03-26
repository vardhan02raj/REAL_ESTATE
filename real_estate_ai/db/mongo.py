from pymongo import MongoClient
from config.settings import settings

client = MongoClient(settings.MONGO_URI)
db = client[settings.DB_NAME]

print("Connected to database:", db.name)