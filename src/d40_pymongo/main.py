from mongo_db import db


client = db.get_mongo_conn()

user_colleciton = db.get_collection(client, "user")

for data in user_colleciton.find():
    print(data)
