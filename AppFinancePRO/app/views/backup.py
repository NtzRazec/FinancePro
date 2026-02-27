
class ExpenseView:
    def __init__(self, user_id, parent):
        self.user_id = user_id
        self.controller = ExpenseController()

        # JANELA MODAL
        self.window = ctk.CTkToplevel(parent)
        self.window.title("FinancePro - Gastos")
        self.window.geometry("1100x700")  # <-- Janela grande
        self.window.grab_set()

        # TÍTULO
        self.title_label = ctk.CTkLabel(
            self.window,
            text="Gerenciar Gastos",
            font=("Segoe UI", 28, "bold")
        )
        self.title_label.pack(pady=20)

        # =======================
        # FORMULÁRIO DE INPUT
        # =======================
        form_frame = ctk.CTkFrame(self.window, fg_color="#F5F5F5")
        form_frame.pack(pady=10, padx=20, fill="x")

        # VALOR
        self.value_entry = ctk.CTkEntry(
            form_frame, width=150, height=40,
            placeholder_text="Valor"
        )
        self.value_entry.grid(row=0, column=0, padx=10, pady=10)

        # CATEGORIA
        self.category_entry = ctk.CTkEntry(
            form_frame, width=200, height=40,
            placeholder_text="Categoria"
        )
        self.category_entry.grid(row=0, column=1, padx=10, pady=10)

        # DESCRIÇÃO
        self.description_entry = ctk.CTkEntry(
            form_frame, width=300, height=40,
            placeholder_text="Descrição"
        )
        self.description_entry.grid(row=0, column=2, padx=10, pady=10)

        # DATA
        self.date_entry = ctk.CTkEntry(
            form_frame, width=150, height=40,
            placeholder_text="YYYY-MM-DD"
        )
        self.date_entry.grid(row=0, column=3, padx=10, pady=10)

        # BOTÃO ADICIONAR
        self.add_btn = ctk.CTkButton(
            form_frame,
            text="Adicionar Gasto",
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            height=40,
            command=self.save_expense
        )
        self.add_btn.grid(row=0, column=4, padx=10, pady=10)

        # =======================
        # LISTA DE GASTOS
        # =======================
        list_label = ctk.CTkLabel(
            self.window,
            text="Gastos Registrados",
            font=("Segoe UI", 22, "bold")
        )
        list_label.pack(pady=15)

        self.list_frame = ctk.CTkScrollableFrame(self.window, width=1000, height=450)
        self.list_frame.pack(pady=10)

        # CARREGAR GASTOS
        self.load_expenses()


    # =============================================
    # FUNÇÃO SALVAR GASTO
    # =============================================
    def save_expense(self):
        value = self.value_entry.get()
        category = self.category_entry.get()
        description = self.description_entry.get()
        date = self.date_entry.get()

        if not value or not category or not description or not date:
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return

        try:
            float(value)
        except:
            messagebox.showerror("Erro", "Valor deve ser um número!")
            return

        # SALVAR NO BANCO
        self.controller.add_expense(
            self.user_id, value, category, description, date
        )

        messagebox.showinfo("Sucesso", "Gasto adicionado!")

        # LIMPAR CAMPOS
        self.value_entry.delete(0, 'end')
        self.category_entry.delete(0, 'end')
        self.description_entry.delete(0, 'end')
        self.date_entry.delete(0, 'end')

        # RECARRREGAR LISTA
        self.load_expenses()


    # =============================================
    # FUNÇÃO PARA CARREGAR A LISTA DE GASTOS
    # =============================================
    def load_expenses(self):
        # Limpar antes
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        expenses = self.controller.get_expenses(self.user_id)

        if not expenses:
            label = ctk.CTkLabel(self.list_frame, text="Nenhum gasto registrado.")
            label.pack(pady=10)
            return

        # Montar tabela simples
        for exp in expenses:
            row = ctk.CTkFrame(self.list_frame, fg_color="white", corner_radius=5)
            row.pack(fill="x", pady=5, padx=10)

            ctk.CTkLabel(row, text=exp.date, width=100).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=exp.category, width=150).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=f"R$ {exp.value}", width=100).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=exp.description).pack(side="left", padx=10)
