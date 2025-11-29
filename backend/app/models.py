from pymongo import MongoClient
from flask import current_app
from werkzeug.security import generate_password_hash, check_password_hash

def get_db():
    client = MongoClient(current_app.config['MONGO_URI'])
    db = client.get_default_database()
    return db

class User:
    @staticmethod
    def find_by_username(username):
        db = get_db()
        return db.users.find_one({'username': username})

    @staticmethod
    def create_user(username, password, role='user'):
        db = get_db()
        hashed = generate_password_hash(password)
        user = {'username': username, 'password': hashed, 'role': role}
        db.users.insert_one(user)
        user.pop('password')
        return user

    @staticmethod
    def verify_user(username, password):
        user = User.find_by_username(username)
        if not user: return None
        if check_password_hash(user['password'], password):
            user.pop('password')
            return user
        return None

class Item:
    @staticmethod
    def list_items(filter_query=None):
        db = get_db()
        q = filter_query or {}
        return list(db.items.find(q))

    @staticmethod
    def get_item(item_id):
        from bson.objectid import ObjectId
        db = get_db()
        return db.items.find_one({'_id': ObjectId(item_id)})

    @staticmethod
    def create_item(data):
        db = get_db()
        db.items.insert_one(data)
        return data

    @staticmethod
    def update_item(item_id, data):
        from bson.objectid import ObjectId
        db = get_db()
        db.items.update_one({'_id': ObjectId(item_id)}, {'$set': data})
        return Item.get_item(item_id)

    @staticmethod
    def delete_item(item_id):
        from bson.objectid import ObjectId
        db = get_db()
        db.items.delete_one({'_id': ObjectId(item_id)})
        return True
