import customtkinter as ctk
from tkinter import messagebox
from controllers.income_controller import IncomeController
from controllers.category_controller import CategoryController


class IncomeView:
    def __init__(self, user_id, parent):
        self.user_id = user_id
        self.controller = IncomeController()

        # ===============================
        # JANELA
        # ===============================
        self.window = ctk.CTkToplevel(parent)
        self.window.title("FinancePro - Receitas")
        self.window.geometry("1200x700")
        self.window.grab_set()

        # ===============================
        # FRAME DE CONTEÚDO
        # ===============================
        self.content_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # ===============================
        # TÍTULO
        # ===============================
        title = ctk.CTkLabel(
            self.content_frame,
            text="Gerenciar Receitas",
            font=("Segoe UI", 32, "bold"),
            text_color="#1F2C38"
        )
        title.pack(pady=20)
        
        
        # ===============================
        # BARRA DE FORMULÁRIO
        # ===============================
        form_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        form_frame.pack(fill="x", pady=10)

        # --- Valor ---
        self.value_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Valor",
            width=150,
            height=40,
            font=("Segoe UI", 14)
        )
        self.value_entry.pack(side="left", padx=10)

        # --- Fonte / Categoria (OptionMenu) ---
        self.source_entry = ctk.CTkOptionMenu(
            form_frame,
            values=self.load_income_categories(),
            width=200,
            height=40,
            font=("Segoe UI", 14)
        )
        self.source_entry.pack(side="left", padx=10)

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
            command=self.save_income
        )
        save_btn.pack(side="left", padx=10)

        # ===============================
        # LISTA DE RECEITAS
        # ===============================
        list_title = ctk.CTkLabel(
            self.content_frame,
            text="Receitas Registradas",
            font=("Segoe UI", 24, "bold"),
            text_color="#1F2C38"
        )
        list_title.pack(pady=10)

        self.list_frame = ctk.CTkScrollableFrame(
            self.content_frame ,
            width=1000,
            height=500,
            fg_color="white",
            corner_radius=15
        )
        self.list_frame.pack(pady=10, fill="both", expand=True)

        # Carregar receitas iniciais
        self.load_incomes()

    # ===================================================
    # Carregar categorias de receitas (tipo = income)
    # ===================================================
    def load_income_categories(self):
        try:
            c = CategoryController()
            categories = c.list_categories_by_type(self.user_id, "income")
            return [cat.name for cat in categories] if categories else ["Salário"]
        except:
            return ["Salário"]

    # ===================================================
    # Salvar nova receita
    # ===================================================
    def save_income(self):
        value = self.value_entry.get()
        source = self.source_entry.get()
        desc = self.desc_entry.get()
        date = self.date_entry.get()

        # Validação
        if not value or not source or not date:
            messagebox.showerror("Erro", "Preencha todos os campos obrigatórios!")
            return

        try:
            float(value)
        except:
            messagebox.showerror("Erro", "O valor deve ser numérico!")
            return

        try:
            self.controller.add_income(
                user_id=self.user_id,
                value=value,
                source=source,
                description=desc,
                date=date
            )
            messagebox.showinfo("Sucesso", "Receita registrada!")

            self.clear_fields()
            self.load_incomes()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar:\n{e}")

    def clear_fields(self):
        self.value_entry.delete(0, "end")
        self.desc_entry.delete(0, "end")
        self.date_entry.delete(0, "end")

    # ===================================================
    # Carregar lista de receitas
    # ===================================================
    def load_incomes(self):
        # Limpa a lista antes de atualizar
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        incomes = self.controller.list_incomes(self.user_id)

        for inc in incomes:

            card = ctk.CTkFrame(
                self.list_frame,
                height=90,
                fg_color="white",
                corner_radius=10
            )
            card.pack(fill="x", pady=8, padx=10)

            # =========================
            # Informações da Receita
            # =========================
            value_label = ctk.CTkLabel(
                card,
                text=f"R$ {inc.value}",
                font=("Segoe UI", 18, "bold"),
                text_color="#1F2C38"
            )
            value_label.place(x=20, y=15)

            cat_label = ctk.CTkLabel(
                card,
                text=inc.source,
                font=("Segoe UI", 15),
                text_color="#167A7A"
            )
            cat_label.place(x=20, y=50)

            desc_label = ctk.CTkLabel(
                card,
                text=inc.description,
                font=("Segoe UI", 14),
                text_color="#444"
            )
            desc_label.place(x=160, y=20)

            date_label = ctk.CTkLabel(
                card,
                text=str(inc.date),
                font=("Segoe UI", 13),
                text_color="#444"
            )
            date_label.place(x=160, y=50)

            # =========================
            # Frame dos botões
            # =========================
            buttons_frame = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )
            buttons_frame.place(relx=0.88, rely=0.25, anchor="e")

            # Botão Editar
            edit_btn = ctk.CTkButton(
                buttons_frame,
                text="Editar",
                width=80,
                fg_color="#167A7A",
                hover_color="#0F5A5A",
                command=lambda inc_id=inc.income_id: self.open_edit_window(inc_id)
            )
            edit_btn.pack(side="left", padx=5)

            # Botão Excluir
            delete_btn = ctk.CTkButton(
                buttons_frame,
                text="Excluir",
                width=80,
                fg_color="#B3261E",
                hover_color="#8A1C17",
                command=lambda inc_id=inc.income_id: self.delete_income(inc_id)
            )
            delete_btn.pack(side="left", padx=5)

    def delete_income(self, income_id):
        if messagebox.askyesno("Confirmar", "Deseja realmente excluir esta receita?"):
            self.controller.delete_income(income_id)
            self.load_incomes()

    def open_edit_window(self, income):
        edit_win = ctk.CTkToplevel(self.window)
        edit_win.title("Editar Receita")
        edit_win.geometry("400x350")
        edit_win.grab_set()

        # Valor
        value_entry = ctk.CTkEntry(
            edit_win, placeholder_text="Valor",
            width=250, height=40
        )
        value_entry.pack(pady=10)
        value_entry.insert(0, income.value)

        # Fonte (source)
        source_entry = ctk.CTkEntry(
            edit_win, placeholder_text="Categoria",
            width=250, height=40
        )
        source_entry.pack(pady=10)
        source_entry.insert(0, income.source)

        # Descrição
        desc_entry = ctk.CTkEntry(
            edit_win, placeholder_text="Descrição",
            width=250, height=40
        )
        desc_entry.pack(pady=10)
        desc_entry.insert(0, income.description)

        # Data
        date_entry = ctk.CTkEntry(
            edit_win, placeholder_text="Data (YYYY-MM-DD)",
            width=250, height=40
        )
        date_entry.pack(pady=10)
        date_entry.insert(0, income.date)

    # Botão salvar edição
        def save_edit():
            try:
                new_data = {
                    "value": value_entry.get(),
                    "source": source_entry.get(),
                    "description": desc_entry.get(),
                    "date": date_entry.get()
                }

                self.controller.update_income(income.income_id, new_data)

                messagebox.showinfo("Sucesso", "Receita atualizada!")
                edit_win.destroy()
                self.load_incomes()

            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar edição:\n{e}")

        save_btn = ctk.CTkButton(
            edit_win, text="Salvar Alterações",
            width=200, height=40,
            fg_color="#167A7A", hover_color="#0F5A5A",
            command=save_edit
        )
        save_btn.pack(pady=15)
