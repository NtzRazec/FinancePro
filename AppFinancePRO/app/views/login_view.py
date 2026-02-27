import customtkinter as ctk
from tkinter import messagebox
from controllers.login_controller import LoginController


class LoginView:

    def __init__(self):
        # Aparência
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("green")

        self.controller = LoginController()

        # Janela principal
        self.window = ctk.CTk()
        self.window.title("FinancePro - Login")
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
            text="Acesso ao FinancePro",
            font=("Segoe UI", 24, "bold"),
            text_color="#1F2C38"
        )
        title_label.pack(pady=40)

        # Email
        self.user_entry = ctk.CTkEntry(
            self.right_frame,
            width=300,
            height=40,
            placeholder_text="Usuário",
            font=("Segoe UI", 14),
        )
        self.user_entry.pack(pady=10)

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

        # Botão Entrar
        login_button = ctk.CTkButton(
            self.right_frame,
            text="Entrar",
            width=300,
            height=40,
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            font=("Segoe UI", 15, "bold"),
            command=self.do_login
        )
        login_button.pack(pady=25)
        
        self.window.bind('<Return>', lambda event: self.do_login())

        # Botão cadastrar
        register_button = ctk.CTkButton(
            self.right_frame,
            text="Criar Conta",
            fg_color="transparent",
            text_color="#167A7A",
            hover_color="#E0E0E0",
            command=self.open_register
        )
        register_button.pack()

        self.window.mainloop()

    # ==============================
    # AÇÕES
    # ==============================
    def do_login(self):
        
        user = self.user_entry.get()
        password = self.password_entry.get()

        user = self.controller.login(user, password)

        if user:
           
            # Fecha tela de login e abre o dashboard
            self.window.destroy()
            from views.dashboard_view import DashboardView
            DashboardView(user.user_id, user)  # passa o user_id REAL para o dashboard

        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos.")

    def open_register(self):
        self.window.destroy()
        from views.register_view import RegisterView
        RegisterView()
