from pymongo import MongoClient

class DatabaseConnection:
    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["financepro"]

    def get_db(self):
        return self.db