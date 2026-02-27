import customtkinter as ctk
from controllers.expense_controller import ExpenseController
from tkinter import messagebox
from controllers.category_controller import CategoryController

class ExpenseView:
    def __init__(self, user_id, parent):
        self.user_id = user_id
        self.controller = ExpenseController()

        # ===============================
        # JANELA
        # ===============================
        self.window = ctk.CTkToplevel(parent)
        self.window.title("FinancePro - Gastos")
        self.window.geometry("1200x700")
        self.window.grab_set()

        # ===============================
        # TÍTULO
        # ===============================
        title = ctk.CTkLabel(
            self.window,
            text="Gerenciar Gastos",
            font=("Segoe UI", 32, "bold"),
            text_color="#1F2C38"
        )
        title.pack(pady=20)

        # ===============================
        # BARRA DE FORMULÁRIO
        # ===============================
        form_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        form_frame.pack(fill="x", pady=10)

        # --- Campo Valor ---
        self.value_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Valor",
            width=150,
            height=40,
            font=("Segoe UI", 14)
        )
        self.value_entry.pack(side="left", padx=10)

        # --- Categoria (OptionMenu) ---
        self.category_entry = ctk.CTkOptionMenu(
            form_frame,
            values=self.load_category_names(),
            width=200,
            height=40,
            font=("Segoe UI", 14)
        )
        self.category_entry.pack(side="left", padx=10)

        # --- Descrição ---
        self.desc_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Descrição",
            width=300,
            height=40,
            font=("Segoe UI", 14)
        )
        self.desc_entry.pack(side="left", padx=10)

        # --- Data ---
        self.date_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Data (YYYY-MM-DD)",
            width=180,
            height=40,
            font=("Segoe UI", 14)
        )
        self.date_entry.pack(side="left", padx=10)

        # --- Botão Salvar ---
        save_btn = ctk.CTkButton(
            form_frame,
            text="Salvar",
            width=140,
            height=40,
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            font=("Segoe UI", 15, "bold"),
            command=self.save_expense
        )
        save_btn.pack(side="left", padx=10)

        # ===============================
        # TÍTULO DA LISTA
        # ===============================
        list_title = ctk.CTkLabel(
            self.window,
            text="Gastos Registrados",
            font=("Segoe UI", 24, "bold"),
            text_color="#1F2C38"
        )
        list_title.pack(pady=10)

        # ===============================
        # LISTA ROLÁVEL
        # ===============================
        self.list_frame = ctk.CTkScrollableFrame(
            self.window,
            width=1000,
            height=500,
            fg_color="white",
            corner_radius=15
        )
        self.list_frame.pack(pady=10, fill="both", expand=True)

        # Carregar dados iniciais
        self.load_expenses()

    # ===================================================
    # Carregar categorias para o OptionMenu
    # ===================================================
    def load_category_names(self):
        try: 
            c = CategoryController()
            categories = c.list_categories_by_type(self.user_id, "Gasto")
            return [cat.name for cat in categories] if categories else ["Outros"]
        except:
            return ["Outros"]

    # ===================================================
    # Salvar novo gasto
    # ===================================================
    def save_expense(self):
        value = self.value_entry.get()
        category = self.category_entry.get()
        desc = self.desc_entry.get()
        date = self.date_entry.get()

        if not value or not category or not date:
            messagebox.showerror("Erro", "Preencha todos os campos obrigatórios!")
            return

        try:
            self.controller.add_expense(
                user_id=self.user_id,
                value=value,
                category=category,
                description=desc,
                date=date
            )
            messagebox.showinfo("Sucesso", "Gasto registrado!")
            self.clear_fields()
            self.load_expenses()
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível salvar:\n{e}")

    def clear_fields(self):
        self.value_entry.delete(0, "end")
        self.desc_entry.delete(0, "end")
        self.date_entry.delete(0, "end")

    # ===================================================
    # Carregar gastos na lista
    # ===================================================
    def load_expenses(self):

    # Limpa lista antes de atualizar
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        expenses = self.controller.list_expenses(self.user_id)

        if not expenses:
            empty_label = ctk.CTkLabel(
                self.list_frame,
                text="Nenhum gasto registrado ainda.",
                font=("Segoe UI", 15),
                text_color="#555"
            )
            empty_label.pack(pady=20)
            return

        for exp in expenses:

            card = ctk.CTkFrame(
                self.list_frame,
                fg_color="white",
                corner_radius=12,
                height=95
            )
            card.pack(fill="x", padx=10, pady=8)

            # VALOR
            value_label = ctk.CTkLabel(
                card,
                text=f"R$ {exp.value}",
                font=("Segoe UI", 20, "bold"),
                text_color="#1F2C38"
            )
            value_label.place(x=20, y=15)

            # CATEGORIA
            cat_label = ctk.CTkLabel(
                card,
                text=exp.category,
                font=("Segoe UI", 15),
                text_color="#167A7A"
            )
            cat_label.place(x=20, y=55)

            # DESCRIÇÃO
            desc_label = ctk.CTkLabel(
                card,
                text=exp.description,
                font=("Segoe UI", 14),
                text_color="#444"
            )
            desc_label.place(x=180, y=20)

            # DATA
            date_label = ctk.CTkLabel(
                card,
                text=str(exp.date),
                font=("Segoe UI", 13),
                text_color="#666"
            )
            date_label.place(x=180, y=55)

            # BOTÃO EDITAR
            edit_btn = ctk.CTkButton(
                card,
                text="Editar",
                width=80,
                height=32,
                fg_color="#E6E6E6",
                text_color="#1F2C38",
                hover_color="#CCCCCC"
            )
            edit_btn.place(relx=0.78, y=30)

            # BOTÃO EXCLUIR
            delete_btn = ctk.CTkButton(
                card,
                text="Excluir",
                width=80,
                height=32,
                fg_color="#CC4B4B",
                hover_color="#B33F3F",
                text_color="white",
                command=lambda exp_id=exp.expense_id: self.delete_expense(exp_id)
            )
            delete_btn.place(relx=0.88, y=30)

    # ===================================================
    # Deletar gasto
    # ===================================================
    def delete_expense(self, exp_id):
        if messagebox.askyesno("Confirmar", "Deseja excluir este gasto?"):
            self.controller.delete_expense(exp_id)
            self.load_expenses()
