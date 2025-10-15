# db.py
class InMemoryDB:
    def __init__(self):
        self._data = {}

    def insert(self, user_id, user_info):
        if user_id in self._data:
            raise ValueError("User already exists")
        self._data[user_id] = user_info

    def get(self, user_id):
        return self._data.get(user_id, None)

    def delete(self, user_id):
        if user_id not in self._data:
            raise ValueError("User not found")
        del self._data[user_id]

    def all_users(self):
        return list(self._data.values())
