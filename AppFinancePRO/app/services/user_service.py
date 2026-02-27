from database.db_connection import DatabaseConnection
from bson import ObjectId
from models.user import User
import hashlib

class UserService:

    def __init__(self):
        db = DatabaseConnection().get_db()
        self.collection = db["users"]

    # Hash
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # Buscar usuário completo
    def get_user(self, user_id):
        
        data = self.collection.find_one({"_id": ObjectId(user_id)})
        if not data:
            return None

        return User(
            user_id=str(data["_id"]),
            username=data.get("username"),
            name=data.get("name"),
            email=data.get("email"),
            password_hash=data.get("password_hash"),
            profile_image=data.get("profile_image")
        )

    # Atualizar informações
    def update_user(self, user_id, new_data: dict):

        if "password" in new_data:
            new_data["password_hash"] = self.hash_password(new_data["password"])
            del new_data["password"]

        self.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": new_data}
        )

        return True
    
    