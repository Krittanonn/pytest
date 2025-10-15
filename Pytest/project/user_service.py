# user_service.py
from db import InMemoryDB

db = InMemoryDB()

def create_user(user_id, name, email):
    if not name or "@" not in email:
        raise ValueError("Invalid user data")
    db.insert(user_id, {"id": user_id, "name": name, "email": email})
    return db.get(user_id)

def get_user(user_id):
    user = db.get(user_id)
    if not user:
        raise ValueError("User not found")
    return user

def delete_user(user_id):
    db.delete(user_id)
    return True
