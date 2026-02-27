import customtkinter as ctk
from tkinter import messagebox, filedialog
from PIL import Image, ImageDraw
import io
import base64


class SettingsView:
    
    def __init__(self, user_id, parent, user, parent_dashboard=None):
        self.parent_dashboard = parent_dashboard  # referência ao dashboard que abriu a tela
        self.user_id = user_id
        self.user = user
        self.window = ctk.CTkToplevel(parent)
        self.window.title("FinancePro - Configurações")
        self.window.geometry("1000x800")
        self.window.resizable(True, True)
        self.window.grab_set()

        self.uploaded_image_base64 = None  # imagem enviada

        # ====================================
        # TÍTULO
        # ====================================
        title = ctk.CTkLabel(
            self.window,
            text="Configurações",
            font=("Segoe UI", 32, "bold"),
            text_color="#1F2C38"
        )
        title.pack(pady=20)

        # ====================================
        # FORM CONTÊINER
        # ====================================
        form = ctk.CTkFrame(self.window, fg_color="white", corner_radius=15)
        form.pack(pady=20, padx=20, fill="both", expand=True)

        # ================================
        # PREVIEW DA IMAGEM DO USUÁRIO
        # ================================
        self.profile_preview = ctk.CTkLabel(form, text="(Sem imagem)")
        self.profile_preview.pack(pady=10)

        self.load_current_image()

        upload_btn = ctk.CTkButton(
            form,
            text="Escolher Imagem",
            width=250,
            height=40,
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            command=self.choose_image
        )
        upload_btn.pack(pady=5)

        # Nome
        self.name_entry = ctk.CTkEntry(
            form,
            placeholder_text="Nome",
            width=300,
            height=40,
            font=("Segoe UI", 14)
        )
        self.name_entry.insert(0, self.user.name)
        self.name_entry.pack(pady=15)

        # Email
        self.email_entry = ctk.CTkEntry(
            form,
            placeholder_text="E-mail",
            width=300,
            height=40,
            font=("Segoe UI", 14)
        )
        self.email_entry.insert(0, self.user.email)
        self.email_entry.pack(pady=15)

        # Nova senha
        self.password_entry = ctk.CTkEntry(
            form,
            placeholder_text="Nova senha (opcional)",
            show="*",
            width=300,
            height=40,
            font=("Segoe UI", 14)
        )
        self.password_entry.pack(pady=15)

        # Tema
        theme_label = ctk.CTkLabel(
            form, text="Tema do aplicativo:",
            font=("Segoe UI", 14),
            text_color="#1F2C38"
        )
        theme_label.pack(pady=5)

        self.theme_choice = ctk.CTkOptionMenu(
            form, values=["Claro", "Escuro"], width=200, height=40
        )
        self.theme_choice.pack(pady=10)

        # BOTÃO SALVAR
        save_btn = ctk.CTkButton(
            form,
            text="Salvar Alterações",
            width=250,
            height=40,
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            font=("Segoe UI", 15, "bold"),
            command=self.save_settings
        )
        save_btn.pack(pady=20)

        # LOGOUT
        logout_btn = ctk.CTkButton(
            form,
            text="Sair da Conta",
            width=250,
            height=40,
            fg_color="#CC3333",
            hover_color="#AA2222",
            font=("Segoe UI", 15, "bold"),
            command=self.logout
        )
        logout_btn.pack(pady=10)

    # -------------------------------------------
    # CARREGAR FOTO ATUAL DO USUÁRIO
    # -------------------------------------------
    def load_current_image(self):
        try:
            if self.user.profile_image:
                img_data = base64.b64decode(self.user.profile_image)
                img = Image.open(io.BytesIO(img_data))
                img = img.resize((120, 120))
                photo = ctk.CTkImage(light_image=img, dark_image=img, size=(120, 120))
                self.profile_preview.configure(image=photo, text="")
                self.profile_preview.image = photo
        except:
            pass

    # -------------------------------------------
    # ESCOLHER IMAGEM DO SISTEMA
    # -------------------------------------------
    def choose_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Imagens", "*.png *.jpg *.jpeg")]
        )
        if not file_path:
            return

        img = Image.open(file_path)
        img = img.resize((120, 120))

        # converter para Base64
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        self.uploaded_image_base64 = base64.b64encode(buffer.getvalue()).decode()

        # atualizar preview
        photo = ctk.CTkImage(light_image=img, dark_image=img, size=(120, 120))
        self.profile_preview.configure(image=photo, text="")
        self.profile_preview.image = photo

    # -------------------------------------------
    # ATUALIZAR IMAGEM NO PREVIEW
    # -------------------------------------------
    
    def update_profile_image(self):
        try:
            # Se o usuário fez upload de uma nova imagem
            if self.uploaded_image_base64:
                img_data = base64.b64decode(self.uploaded_image_base64)
                img = Image.open(io.BytesIO(img_data))

            # Caso contrário, usa a imagem atual do usuário
            elif self.user.profile_image:
                img_data = base64.b64decode(self.user.profile_image)
                img = Image.open(io.BytesIO(img_data))

            else:
                # Se não tiver nenhuma imagem, usa a padrão
                from PIL import Image
                import os

                BASE_DIR = os.path.dirname(os.path.abspath(__file__))
                default_image = os.path.join(BASE_DIR, "../assets/padrão.png")
                img = Image.open(default_image)

            # Criar imagem redonda
            img = img.resize((120, 120))
            mask = Image.new("L", img.size, 0)
            draw = ImageDraw.Draw(mask)
            draw.ellipse((0, 0, img.size[0], img.size[1]), fill=255)
            img.putalpha(mask)

            # Atualizar preview
            photo = ctk.CTkImage(light_image=img, dark_image=img, size=(120, 120))
            self.profile_preview.configure(image=photo, text="")
            self.profile_preview.image = photo

        except Exception as e:
            print("Erro ao atualizar imagem no Settings:", e)

    # -------------------------------------------
    # SALVAR CONFIGURAÇÕES
    # -------------------------------------------

    def save_settings(self):
        name = self.name_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()
        theme = self.theme_choice.get()

        new_data = {
            "name": name,
            "email": email,
        }

        if password:
            new_data["password"] = password

        if self.uploaded_image_base64:
            new_data["profile_image"] = self.uploaded_image_base64

        from controllers.user_controller import UserController
        uc = UserController()
        uc.update_user(self.user_id, new_data)

        # 🔥 Atualizar o Dashboard
        if self.parent_dashboard:
            self.parent_dashboard.refresh_profile_image()

        messagebox.showinfo("Sucesso", "Configurações atualizadas!")

        # Atualizar tema
        if theme == "Escuro":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")
    # -------------------------------------------
    # LOGOUT
    # -------------------------------------------
    
    def logout(self):
        from views.login_view import LoginView
        if messagebox.askyesno("Confirmar", "Deseja realmente sair da conta?"):
            self.window.destroy()
            LoginView()
