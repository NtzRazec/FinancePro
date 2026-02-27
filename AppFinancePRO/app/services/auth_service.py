import hashlib
from models.user import User
from database.db_connection import DatabaseConnection
from bson import ObjectId
import base64


class AuthService:
    def __init__(self):
        self.db = DatabaseConnection().get_db()
        self.collection = self.db["users"]
        

    # ========================================
    # HASH SENHA
    # ========================================
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # ========================================
    # REGISTRO
    # ========================================
    def register(self, username, password, name, email, profile_image=None):
        password_hash = self.hash_password(password)

        # Converter imagem para Base64 caso exista
        image_b64 = None
        if profile_image:
            with open(profile_image, "rb") as img_file:
                image_b64 = base64.b64encode(img_file.read()).decode()

        # documento a ser salvo
        user_data = {
            "name": name,
            "username": username,
            "email": email,
            "password_hash": password_hash,
            "profile_image": image_b64
        }
        

        result = self.collection.insert_one(user_data)
        return str(result.inserted_id)

    # ========================================
    # LOGIN
    # ========================================
    def login(self, username, password):

        user_data = self.collection.find_one({"username": username})

        if not user_data:
            return None

        password_hash = self.hash_password(password)

        if password_hash != user_data["password_hash"]:
            return None

        # Montar o objeto User
        return User(
            user_id=str(user_data["_id"]),
            name=user_data["name"],
            email=user_data["email"],
            password_hash=user_data["password_hash"],
            profile_image=user_data.get("profile_image")
        )
