from services.income_service import IncomeService

class IncomeController:
    def __init__(self):
        self.service = IncomeService()

    def add_income(self, user_id, value, source, description, date):
        if not value or not source or not date:
            raise ValueError("Valor, fonte e data são obrigatórios.")

        try:
            value = float(value)
        except:
            raise ValueError("O valor deve ser um número válido.")

        return self.service.add_income(
            user_id=user_id,
            value=value,
            source=source,
            description=description,
            date=date
        )

    def list_incomes(self, user_id):
        return self.service.get_incomes_by_user(user_id)

    def update_income(self, income_id, new_data):
        return self.service.update_income(income_id, new_data)

    def delete_income(self, income_id):
        return self.service.delete_income(income_id)
