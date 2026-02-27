from bson import ObjectId
from database.db_connection import DatabaseConnection
from models.expense import Expense

class ExpenseService:

    def __init__(self):
        db = DatabaseConnection().get_db()
        self.collection = db["expenses"]

    def add_expense(self, user_id, value, category, description, date):
        data = {
            "user_id": user_id,
            "value": value,
            "category": category,
            "description": description,
            "date": date
        }
        result = self.collection.insert_one(data)
        return str(result.inserted_id)

    def get_expenses_by_user(self, user_id):
        data_list = self.collection.find({"user_id": user_id})

        expenses = []
        for data in data_list:
            expenses.append(
                Expense(
                    expense_id=str(data["_id"]),
                    user_id=data["user_id"],
                    value=data["value"],
                    category=data["category"],
                    description=data["description"],
                    date=data["date"]
                )
            )
        return expenses

    def get_expenses_by_category(self, user_id, category):
        data_list = self.collection.find({"user_id": user_id, "category": category})

        expenses = []
        for data in data_list:
            expenses.append(
                Expense(
                    expense_id=str(data["_id"]),
                    user_id=data["user_id"],
                    value=data["value"],
                    category=data["category"],
                    description=data["description"],
                    date=data["date"]
                )
            )
        return expenses

    def update_expense(self, expense_id, new_data: dict):
        result = self.collection.update_one(
            {"_id": ObjectId(expense_id)},
            {"$set": new_data}
        )
        return result.modified_count > 0

    def delete_expense(self, expense_id):
        result = self.collection.delete_one({"_id": ObjectId(expense_id)})
        return result.deleted_count > 0
