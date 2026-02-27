from datetime import datetime
from services.expense_service import ExpenseService
from services.income_service import IncomeService
from services.category_service import CategoryService

class DashboardService:

    def __init__(self):
        self.expense_service = ExpenseService()
        self.income_service = IncomeService()
        self.category_service = CategoryService()

    # ===============================
    # TOTAL DAS RECEITAS DO USUÁRIO
    # ===============================
    def get_total_income(self, user_id):
        incomes = self.income_service.get_incomes_by_user(user_id)
        total = sum(float(inc.value) for inc in incomes)
        return total

    # ===============================
    # TOTAL DAS DESPESAS DO USUÁRIO
    # ===============================
    def get_total_expenses(self, user_id):
        expenses = self.expense_service.get_expenses_by_user(user_id)
        total = sum(float(exp.value) for exp in expenses)
        return total

    # ===============================
    # SALDO FINAL
    # ===============================
    def get_balance(self, user_id):
        total_income = self.get_total_income(user_id)
        total_expenses = self.get_total_expenses(user_id)
        return total_income - total_expenses

    # ===============================
    # TOTAL DO MÊS ATUAL
    # ===============================
    def get_month_summary(self, user_id):
        now = datetime.now()
        current_month = now.strftime("%Y-%m")

        incomes = self.income_service.get_incomes_by_user(user_id)
        expenses = self.expense_service.get_expenses_by_user(user_id)

        total_income_month = sum(
            float(i.value) for i in incomes
            if str(i.date).startswith(current_month)
        )

        total_expenses_month = sum(
            float(e.value) for e in expenses
            if str(e.date).startswith(current_month)
        )

        return {
            "income": total_income_month,
            "expenses": total_expenses_month,
            "balance": total_income_month - total_expenses_month
        }

    # ===============================
    # GASTOS POR CATEGORIA
    # ===============================
    def get_expenses_by_category(self, user_id):
        expenses = self.expense_service.get_expenses_by_user(user_id)
        result = {}

        for exp in expenses:
            if exp.category not in result:
                result[exp.category] = 0
            result[exp.category] += float(exp.value)

        return result

    # ===============================
    # ÚLTIMAS TRANSAÇÕES (5 registros)
    # ===============================
    def get_recent_transactions(self, user_id):
        expenses = self.expense_service.get_expenses_by_user(user_id)
        incomes = self.income_service.get_incomes_by_user(user_id)

        # criar lista unificada
        all_data = []

        for inc in incomes:
            all_data.append({
                "type": "income",
                "value": inc.value,
                "description": inc.description,
                "date": inc.date
            })

        for exp in expenses:
            all_data.append({
                "type": "expense",
                "value": exp.value,
                "description": exp.description,
                "date": exp.date
            })

        # ordenar por data (mais recente primeiro)
        all_data = sorted(all_data, key=lambda x: str(x["date"]), reverse=True)

        return all_data[:5]  # retorna só os 5 primeiros
