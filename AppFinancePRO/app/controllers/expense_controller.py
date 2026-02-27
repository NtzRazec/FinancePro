from services.expense_service import ExpenseService

class ExpenseController:
    def __init__(self):
        self.service = ExpenseService()

    def add_expense(self, user_id, value, category, description, date):
        return self.service.add_expense(user_id, value, category, description, date)

    def get_expenses(self, user_id):
        return self.service.get_expenses_by_user(user_id)
    
    def delete_expense(self, expense_id):
        return self.service.delete_expense(expense_id)
    
    def list_expenses(self, user_id):
        return self.service.get_expenses_by_user(user_id)