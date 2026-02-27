from bson import ObjectId
from database.db_connection import DatabaseConnection
from models.income import Income

class IncomeService:

    def __init__(self):
        db = DatabaseConnection().get_db()
        self.collection = db["incomes"]

    # =====================================
    # ADICIONAR RECEITA
    # =====================================
    def add_income(self, user_id, value, source, description, date):
        data = {
            "user_id": user_id,
            "value": value,
            "source": source,
            "description": description,
            "date": date
        }

        result = self.collection.insert_one(data)
        return str(result.inserted_id)

    # =====================================
    # LISTAR TODAS AS RECEITAS DO USUÁRIO
    # =====================================
    def get_incomes_by_user(self, user_id):
        data_list = self.collection.find({"user_id": user_id})
        incomes = []

        for data in data_list:
            incomes.append(
                Income(
                    income_id=str(data["_id"]),
                    user_id=data["user_id"],
                    value=data["value"],
                    source=data.get("source", ""),
                    description=data.get("description", ""),
                    date=data.get("date", "")
                )
            )
        return incomes

    # =====================================
    # LISTAR RECEITAS POR FONTE
    # =====================================
    def get_incomes_by_source(self, user_id, source):
        data_list = self.collection.find({"user_id": user_id, "source": source})
        incomes = []

        for data in data_list:
            incomes.append(
                Income(
                    income_id=str(data["_id"]),
                    user_id=data["user_id"],
                    value=data["value"],
                    source=data.get("source", ""),
                    description=data.get("description", ""),
                    date=data.get("date", "")
                )
            )
        return incomes

    # =====================================
    # ATUALIZAR RECEITA
    # =====================================
    def update_income(self, income_id, new_data):
        result = self.collection.update_one(
            {"_id": ObjectId(income_id)},
            {"$set": new_data}
        )
        return result.modified_count > 0

    # =====================================
    # DELETAR RECEITA
    # =====================================
    def delete_income(self, income_id):
        result = self.collection.delete_one({"_id": ObjectId(income_id)})
        return result.deleted_count > 0
    # =====================================