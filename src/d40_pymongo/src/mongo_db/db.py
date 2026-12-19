# mongo_db/db.py

from pymongo import MongoClient


MONGO_URI = (
    "mongodb://admin:admin@127.0.0.1:27018/"
    "learn_python?authSource=admin"
)


def get_mongo_conn():
    """创建 MongoDB 客户端。"""
    return MongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=5000,
    )


def get_collection(client, collection_name):
    """获取 learn_python 数据库中的指定集合。"""
    return client["learn_python"][collection_name]
