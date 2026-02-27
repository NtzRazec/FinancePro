import customtkinter as ctk
from tkinter import messagebox
from controllers.category_controller import CategoryController


class CategoryView:

    def __init__(self, user_id, parent):
        self.user_id = user_id
        self.controller = CategoryController()

        # Janela modal
        self.window = ctk.CTkToplevel(parent)
        self.window.title("FinancePro - Categorias")
        self.window.geometry("900x600")
        self.window.grab_set()

        # ===========================
        # TÍTULO
        # ===========================
        title = ctk.CTkLabel(
            self.window,
            text="Gerenciar Categorias",
            font=("Segoe UI", 26, "bold"),
            text_color="#1F2C38"
        )
        title.pack(pady=20)

        # ===========================
        # FORMULÁRIO
        # ===========================
        form_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        form_frame.pack(pady=10)

        # Nome da categoria
        self.name_entry = ctk.CTkEntry(
            form_frame, width=300, placeholder_text="Nome da categoria"
        )
        self.name_entry.grid(row=0, column=0, padx=10)

        # Tipo (select)
        self.type_select = ctk.CTkOptionMenu(
            form_frame,
            width=160,
            values=["Gasto", "Receita"]
        )
        self.type_select.set("Receita")
        self.type_select.grid(row=0, column=1, padx=10)

        # Botão salvar
        save_btn = ctk.CTkButton(
            form_frame,
            text="Salvar",
            width=120,
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            command=self.save_category
        )
        save_btn.grid(row=0, column=2, padx=10)

        # ===========================
        # TÍTULO DA LISTA
        # ===========================
        list_title = ctk.CTkLabel(
            self.window,
            text="Categorias Registradas",
            font=("Segoe UI", 22, "bold"),
            text_color="#1F2C38"
        )
        list_title.pack(pady=15)

        # ===========================
        # LISTA ROLÁVEL
        # ===========================
        self.list_frame = ctk.CTkScrollableFrame(
            self.window,
            width=820,
            height=380,
            fg_color="white",
            corner_radius=15
        )
        self.list_frame.pack()

        # Carregar categorias existentes
        self.load_categories()

    # ===========================
    # SALVAR CATEGORIA
    # ===========================
    def save_category(self):
        name = self.name_entry.get().strip()
        type_value = self.type_select.get()

        try:
            self.controller.add_category(self.user_id, name, type_value)
            messagebox.showinfo("Sucesso", "Categoria adicionada!")
            self.name_entry.delete(0, "end")
            self.load_categories()  # atualizar lista

        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # ===========================
    # CARREGAR LISTA DE CATEGORIAS
    # ===========================
    def load_categories(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        categories = self.controller.list_categories(self.user_id)

        for cat in categories:
            row = ctk.CTkFrame(self.list_frame, fg_color="transparent")
            row.pack(fill="x", pady=5, padx=10)

            label = ctk.CTkLabel(
                row,
                text=f"{cat.name}   ({'Despesa' if cat.type=='Gasto' else 'Receita'})",
                font=("Segoe UI", 18, "bold"),
                anchor="w"
            )
            label.pack(side="left", padx=10, pady=5)

            # # Botão Editar
            # edit_btn = ctk.CTkButton(
            #     row,
            #     text="Editar",
            #     width=80,
            #     fg_color="#F0F0F0",
            #     text_color="#000",
            #     hover_color="#E0E0E0",
            #     command=lambda c=cat: self.edit_category(c)
            # )
            # edit_btn.pack(side="right", padx=10)

            # Botão Excluir
            del_btn = ctk.CTkButton(
                row,
                text="Excluir",
                width=80,
                fg_color="#D9534F",
                hover_color="#C9302C",
                command=lambda c=cat: self.delete_category(c.category_id)
            )
            del_btn.pack(side="right")

    # ===========================
    # EXCLUIR CATEGORIA
    # ===========================
    def delete_category(self, category_id):
        if messagebox.askyesno("Confirmar", "Deseja excluir esta categoria?"):
            self.controller.delete_category(category_id)
            self.load_categories()

    # # ===========================
    # # EDITAR CATEGORIA
    # # ===========================
    # def edit_category(self, category):
    #     messagebox.showinfo("Editar", "Função editar será adicionada depois.")