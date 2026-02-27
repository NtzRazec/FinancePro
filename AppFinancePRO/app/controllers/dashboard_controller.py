from services.dashboard_service import DashboardService

class DashboardController:

    def __init__(self):
        self.service = DashboardService()

    # ============================
    # SALDO TOTAL
    # ============================
    def get_balance(self, user_id):
        return self.service.get_balance(user_id)

    # ============================
    # TOTAL DE RECEITAS
    # ============================
    def get_total_income(self, user_id):
        return self.service.get_total_income(user_id)

    # ============================
    # TOTAL DE DESPESAS
    # ============================
    def get_total_expenses(self, user_id):
        return self.service.get_total_expenses(user_id)

    # ============================
    # RESUMO DO MÊS ATUAL
    # ============================
    def get_month_summary(self, user_id):
        return self.service.get_month_summary(user_id)

    # ============================
    # GASTOS POR CATEGORIA (para gráficos)
    # ============================
    def get_expenses_by_category(self, user_id):
        return self.service.get_expenses_by_category(user_id)

    # ============================
    # ÚLTIMAS TRANSAÇÕES (lista no dashboard)
    # ============================
    def get_recent_transactions(self, user_id):
        return self.service.get_recent_transactions(user_id)
