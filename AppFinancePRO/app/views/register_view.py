import customtkinter as ctk
from tkinter import messagebox
from controllers.login_controller import LoginController


class RegisterView:

    def __init__(self):

        # Aparência
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("green")

        self.controller = LoginController()

        # Janela principal
        self.window = ctk.CTk()
        self.window.title("FinancePro - Cadastro")
        self.window.geometry("900x500")
        self.window.resizable(False, False)

        # ==========================
        # LADO ESQUERDO (LOGO)
        # ==========================
        self.left_frame = ctk.CTkFrame(
            self.window,
            width=300,
            fg_color="#1F2C38"
        )
        self.left_frame.pack(side="left", fill="y")

        logo_label = ctk.CTkLabel(
            self.left_frame,
            text="FinancePro",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        )
        logo_label.place(relx=0.5, rely=0.5, anchor="center")

        # ==========================
        # LADO DIREITO (FORM)
        # ==========================
        self.right_frame = ctk.CTkFrame(
            self.window,
            fg_color="#F4F5F7"
        )
        self.right_frame.pack(side="right", expand=True, fill="both")

        title_label = ctk.CTkLabel(
            self.right_frame,
            text="Crie sua Conta",
            font=("Segoe UI", 24, "bold"),
            text_color="#1F2C38"
        )
        title_label.pack(pady=30)

        # Nome
        self.name_entry = ctk.CTkEntry(
            self.right_frame,
            width=300,
            height=40,
            placeholder_text="Nome completo",
            font=("Segoe UI", 14)
        )
        self.name_entry.pack(pady=10)
        
        #usuario
        self.username_entry = ctk.CTkEntry(
            self.right_frame,
            width=300,
            height=40,
            placeholder_text="Usuário",
            font=("Segoe UI", 14)
        )
        self.username_entry.pack(pady=10)
        
        # Email
        self.email_entry = ctk.CTkEntry(
            self.right_frame,
            width=300,
            height=40,
            placeholder_text="E-mail",
            font=("Segoe UI", 14)
        )
        self.email_entry.pack(pady=10)

        # Senha
        self.password_entry = ctk.CTkEntry(
            self.right_frame,
            width=300,
            height=40,
            placeholder_text="Senha",
            font=("Segoe UI", 14),
            show="*"
        )
        self.password_entry.pack(pady=10)

        # Botão Criar Conta
        register_button = ctk.CTkButton(
            self.right_frame,
            text="Criar Conta",
            width=300,
            height=40,
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            font=("Segoe UI", 15, "bold"),
            command=self.do_register
        )
        register_button.pack(pady=25)

        # Botão Voltar ao Login
        back_button = ctk.CTkButton(
            self.right_frame,
            text="Voltar ao Login",
            fg_color="transparent",
            text_color="#167A7A",
            hover_color="#E0E0E0",
            command=self.back_to_login
        )
        back_button.pack()

        self.window.mainloop()

    # ==============================
    # AÇÕES
    # ==============================
    def do_register(self):
        name = self.name_entry.get()
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()

        if not name or not username or not email or not password:
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return

        if len(password) < 8:
            messagebox.showerror("Erro", "A senha deve ter pelo menos 8 caracteres.")
            return

        try:
            self.controller.register(username, name, email, password)
            messagebox.showinfo("Sucesso", "Conta criada com sucesso!")
            self.window.destroy()
            from views.login_view import LoginView
            LoginView()
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível criar a conta:\n{e}")

    def back_to_login(self):
        self.window.destroy()
        from views.login_view import LoginView
        LoginView()
