from bson import ObjectId
from database.db_connection import DatabaseConnection
from models.category import Category

class CategoryService:

    def __init__(self):
        db = DatabaseConnection().get_db()
        self.collection = db["categories"]

    # ============================
    # CREATE — adicionar categoria
    # ============================
    def add_category(self, user_id, name, type):
        """
        type pode ser:
        - "expense" (despesas)
        - "income" (receitas)
        """
        data = {
            "user_id": user_id,
            "name": name,
            "type": type
        }

        result = self.collection.insert_one(data)
        return str(result.inserted_id)

    # ============================
    # READ — listar categorias do usuário
    # ============================
    def get_categories_by_user(self, user_id):
        data_list = self.collection.find({"user_id": user_id})

        categories = []
        for data in data_list:
            categories.append(
                Category(
                    category_id=str(data["_id"]),
                    user_id=data["user_id"],
                    name=data["name"],
                    type=data["type"],
                )
            )
        return categories

    # ============================
    # READ — listar categorias por tipo
    # ============================
    def get_categories_by_type(self, user_id, type):
        """
        type = "expense" ou "income"
        """
        data_list = self.collection.find({
            "user_id": user_id,
            "type": type
        })

        categories = []
        for data in data_list:
            categories.append(
                Category(
                    category_id=str(data["_id"]),
                    user_id=data["user_id"],
                    name=data["name"],
                    type=data["type"],
                )
            )
        return categories

    # ============================
    # UPDATE — editar categoria
    # ============================
    def update_category(self, category_id, new_data: dict):
        result = self.collection.update_one(
            {"_id": ObjectId(category_id)},
            {"$set": new_data}
        )
        return result.modified_count > 0

    # ============================
    # DELETE — remover categoria
    # ============================
    def delete_category(self, category_id):
        result = self.collection.delete_one({"_id": ObjectId(category_id)})
        return result.deleted_count > 0
