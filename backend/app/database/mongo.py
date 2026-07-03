from pymongo import MongoClient
from pymongo.database import Database
from app.config.settings import get_settings


settings = get_settings()

mongo_client: MongoClient = MongoClient(settings.MONGO_URL)
mongo_db: Database = mongo_client[settings.MONGO_DB]


def get_mongo_db() -> Database:
    return mongo_db


def close_mongo_connection() -> None:
    mongo_client.close()
