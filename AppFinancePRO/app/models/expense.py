# Desepesas

class Expense:
    def __init__(self, expense_id, user_id, value, category, description, date):
        self.expense_id = expense_id
        self.user_id = user_id
        self.value = value
        self.category = category
        self.description = description
        self.date = date
