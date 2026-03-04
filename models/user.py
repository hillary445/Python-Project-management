import json
from utils.storage import load_json, save_json

class User:
    FILE = "data/users.json"
    _id_counter = 1

    def __init__(self, name, email, user_id=None):
        self.id = user_id or User._id_counter
        self.name = name
        self.email = email
        if user_id is None:
            User._id_counter += 1

    def __str__(self):
        return f"{self.id}: {self.name} ({self.email})"

    @classmethod
    def load_users(cls):
        data = load_json(cls.FILE)
        users = []
        for u in data:
            users.append(User(u['name'], u['email'], u['id']))
        if users:
            cls._id_counter = max(u.id for u in users) + 1
        return users

    @classmethod
    def save_users(cls, users):
        data = [{"id": u.id, "name": u.name, "email": u.email} for u in users]
        save_json(cls.FILE, data)