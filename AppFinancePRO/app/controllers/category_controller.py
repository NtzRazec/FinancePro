from services.category_service import CategoryService

class CategoryController:

    def __init__(self):
        self.service = CategoryService()

    # ============================
    # ADICIONAR CATEGORIA
    # ============================
    def add_category(self, user_id, name, type):
        if not name or not type:
            raise ValueError("Nome e tipo são obrigatórios.")

        if type not in ["Gasto", "Receita"]:
            raise ValueError("O tipo deve ser 'Gasto' ou 'Receita'.")

        return self.service.add_category(
            user_id=user_id,
            name=name,
            type=type
        )

    # ============================
    # LISTAR TODAS AS CATEGORIAS DO USUÁRIO
    # ============================
    def list_categories(self, user_id):
        return self.service.get_categories_by_user(user_id)

    # ============================
    # LISTAR POR TIPO
    # ============================
    def list_categories_by_type(self, user_id, type):
        if type not in ["Gasto", "Receita"]:
            raise ValueError("O tipo deve ser 'Gasto' ou 'Receita'.")

        return self.service.get_categories_by_type(user_id, type)

    # ============================
    # EDITAR CATEGORIA
    # ============================
    def update_category(self, category_id, new_data):
        # Validação opcional
        if "type" in new_data and new_data["type"] not in ["Gasto", "Receita"]:
            raise ValueError("O tipo deve ser 'Gasto' ou 'Receita'.")

        return self.service.update_category(category_id, new_data)

    # ============================
    # DELETAR CATEGORIA
    # ============================
    def delete_category(self, category_id):
        return self.service.delete_category(category_id)
