import customtkinter as ctk
from views.settings_view import SettingsView
from controllers.dashboard_controller import DashboardController
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import ImageTk, ImageDraw, Image
from customtkinter import CTkImage
import base64
import io
import os


class DashboardView:

    def __init__(self, user_id, user):
    
        self.user_id = user_id
        self.user = user
        self.controller = DashboardController()

        # Tema
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("green")

        # -------------------------
        # JANELA PRINCIPAL
        # -------------------------
        self.window = ctk.CTk()
        self.window.title("FinancePro - Dashboard")
        self.window.state("zoomed")
        self.window.resizable(True, True)
        
        self.window.bind("<F5>", lambda event: self.full_refresh()          )

        # -------------------------
        # SIDEBAR
        # -------------------------
        self.sidebar = ctk.CTkFrame(
            self.window,
            fg_color="#1F2C38",
            width=260
        )
        self.sidebar.pack(side="left", fill="y")

        self.profile_frame = ctk.CTkFrame(self.sidebar,fg_color="transparent")
        self.profile_frame.pack(pady=40)
        
        # -------------------------
        # PERFIL DO USUÁRIO (OK!)
        # -------------------------
        self.load_profile_section()      # <<--- AGORA AQUI FUNCIONA!

        # -------------------------
        # BOTÕES DA SIDEBAR
        # -------------------------
        self.create_sidebar_button("Dashboard", command=self.open_dashboard, active=True)
        self.create_sidebar_button("Gastos", command=self.open_expenses)
        self.create_sidebar_button("Receitas", command=self.open_incomes)
        self.create_sidebar_button("Categorias", command=self.open_categories)
        self.create_sidebar_button("Configurações", command=self.open_settings)

        # -------------------------
        # ÁREA PRINCIPAL
        # -------------------------
        self.main_area = ctk.CTkFrame(
            self.window,
            fg_color="#F4F5F7"
        )
        self.main_area.pack(side="right", expand=True, fill="both")

        refresh_button = ctk.CTkButton(
            self.main_area,
            text="⟳ Atualizar",
            fg_color="#167A7A",
            hover_color="#0F5A5A",
            width=120, height=35,
            corner_radius=10,
            command=self.refresh_dashboard
        )
        refresh_button.pack(anchor="ne", padx=40, pady=(20, 0))

        # -------------------------
        # CARDS (aqui mantém)
        # -------------------------
        self.cards_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        self.cards_frame.pack(pady=30)

        self.balance_card = self.create_card(self.cards_frame, "Saldo Total", "R$ 0,00")
        self.balance_card.pack(side="left", padx=25)

        self.income_card = self.create_card(self.cards_frame, "Receitas", "R$ 0,00")
        self.income_card.pack(side="left", padx=25)

        self.expense_card = self.create_card(self.cards_frame, "Gastos", "R$ 0,00")
        self.expense_card.pack(side="left", padx=25)

        # -------------------------
        # GRÁFICO
        # -------------------------
        graphic_title = ctk.CTkLabel(
            self.main_area,
            text="Resumo por Categoria",
            font=("Segoe UI", 20, "bold"),
            text_color="#1F2C38"
        )
        graphic_title.pack(anchor="w", padx=40)

        self.graphic_frame = ctk.CTkFrame(
            self.main_area,
            height=300,
            fg_color="white",
            corner_radius=15
        )
        self.graphic_frame.pack(padx=40, pady=15, fill="x")

        placeholder_graphic = ctk.CTkLabel(
            self.graphic_frame,
            text="📊 Gráfico será exibido aqui",
            font=("Segoe UI", 18)
        )
        placeholder_graphic.place(relx=0.5, rely=0.5, anchor="center")

        # -------------------------
        # ÚLTIMAS TRANSAÇÕES
        # -------------------------
        
        last_title = ctk.CTkLabel(
            self.main_area,
            text="Últimas Transações",
            font=("Segoe UI", 20, "bold"),
            text_color="#1F2C38"
        )
        last_title.pack(anchor="w", padx=40)

        self.transactions_list = ctk.CTkScrollableFrame(
            self.main_area,
            width=900,
            height=220,
            fg_color="white",
            corner_radius=15
        )
        self.transactions_list.pack(padx=40, pady=10, fill="x")

        # -------------------------
        # CARREGAR DADOS
        # -------------------------
        
        self.load_dashboard_data()

        self.window.mainloop()

    def full_refresh(self):
        from controllers.user_controller import UserController
        uc = UserController()

        self.user = uc.get_user(self.user_id)  # pega user atualizado

        # recarregar foto e nome
        self.load_profile_section()

        # recarregar dashboard
        self.refresh_dashboard()
    
    def load_profile_section(self):

    # Limpa conteúdo anterior
        for widget in self.profile_frame.winfo_children():
            widget.destroy()

        # Caminho da imagem padrão
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        default_image = os.path.join(BASE_DIR, "../assets/padrão.png")

        # Carregar imagem
        if getattr(self.user, "profile_image", None):
            img_data = base64.b64decode(self.user.profile_image)
            img = Image.open(io.BytesIO(img_data))
        else:
            img = Image.open(default_image)

        img = img.resize((90, 90))
        mask = Image.new("L", img.size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, img.size[0], img.size[1]), fill=255)
        img.putalpha(mask)

        photo = ctk.CTkImage(light_image=img, dark_image=img, size=(90, 90))
        # Foto
        self.photo_label = ctk.CTkLabel(self.profile_frame, image=photo, text="")
        self.photo_label.image = photo
        self.photo_label.pack(pady=(0, 5))

        # Nome
        self.name_label = ctk.CTkLabel(
            self.profile_frame,
            text=self.user.name,
            font=("Segoe UI", 17, "bold"),
            text_color="white"
        )
        self.name_label.pack()
        
    def create_card(self, parent, title, value):
        card = ctk.CTkFrame(
            parent,
            width=280,
            height=140,
            fg_color="white",
            corner_radius=20
        )

        title_label = ctk.CTkLabel(
            card,
            text=title,
            text_color="#1F2C38",
            font=("Segoe UI", 18, "bold")
        )
        title_label.place(relx=0.5, rely=0.25, anchor="center")

        value_label = ctk.CTkLabel(
            card,
            text=value,
            text_color="#1F2C38",
            font=("Segoe UI", 22, "bold")
        )
        value_label.place(relx=0.5, rely=0.65, anchor="center")

        # Guardar referência para alterar depois
        card.value_label = value_label

        return card

    def load_dashboard_data(self):
        balance = self.controller.get_balance(self.user_id)
        income = self.controller.get_total_income(self.user_id)
        expenses = self.controller.get_total_expenses(self.user_id)
        transactions = self.controller.get_recent_transactions(self.user_id)

        
        # Atualizar cards
        self.balance_card.value_label.configure(text=f"R$ {balance:.2f}")
        self.income_card.value_label.configure(text=f"R$ {income:.2f}")
        self.expense_card.value_label.configure(text=f"R$ {expenses:.2f}")
        
        #chamar graphic
        self.show_savings_barchart()
        
        #limpar lista antiga
        for widget in self.transactions_list.winfo_children():
            widget.destroy()
            

        # Adicionar transações
        for t in transactions:
            color = "#22AA22" if t["type"] == "income" else "#CC3333"

            item = ctk.CTkLabel(
                self.transactions_list,
                text=f"{t['date']} — {t['description']} | R$ {t['value']}",
                text_color=color,
                font=("Segoe UI", 16)
            )
            item.pack(anchor="w", pady=5, padx=15)
    
    def create_sidebar_button(self, text, command=None, active=False):
        if active:
            color = "#167A7A"
            text_color = "white"
        else:
            color = "transparent"
            text_color = "white"

        btn = ctk.CTkButton(
            self.sidebar,
            text=text,
            fg_color=color,
            text_color=text_color,
            hover_color="#0F5A5A" if active else "#2C3E50",
            width=200,
            command=command
        )
        btn.pack(pady=8)
        # ============================
        # NAVEGAÇÃO ENTRE TELAS
        # ============================

    def open_dashboard(self):
        pass  # Já está na dashboard

    def open_expenses(self):
        from views.expenses_view import ExpenseView
        ExpenseView(self.user_id, self.window)

    def open_incomes(self):
        from views.incomes_view import IncomeView
        IncomeView(self.user_id, self.window)

    def open_categories(self):
        from views.category_view import CategoryView
        CategoryView(self.user_id, self.window)
    
    def open_settings(self):
            from views.settings_view import SettingsView
            SettingsView(self.user_id, self.window, self.user, parent_dashboard=self)
     
    def refresh_dashboard(self):
    # Apaga itens antigos da lista de transações
        for widget in self.transactions_list.winfo_children():
            widget.destroy()

            # Recarrega tudo
        self.load_dashboard_data()

    def refresh_profile_image(self):
        from controllers.user_controller import UserController
        uc = UserController()
            
        self.user = uc.get_user(self.user_id)

        if getattr(self.user, "profile_image", None):
            img_data = base64.b64decode(self.user.profile_image)
            img = Image.open(io.BytesIO(img_data))
        else:
            BASE_DIR = os.path.dirname(os.path.abspath(__file__))
            default_image = os.path.join(BASE_DIR, "../assets/padrão.png")
            img = Image.open(default_image)

        img = img.resize((90, 90))
        mask = Image.new("L", img.size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, img.size[0], img.size[1]), fill=255)
        img.putalpha(mask)

        photo = ctk.CTkImage(light_image=img, dark_image=img, size=(90, 90))

        self.photo_label.configure(image=photo)
        self.photo_label.image = photo

        self.name_label.configure(text=self.user.name)
            
    def show_savings_barchart(self):
    # Limpa qualquer gráfico anterior
        for widget in self.graphic_frame.winfo_children():
            widget.destroy()

        # Dados
        income = self.controller.get_total_income(self.user_id)
        expenses = self.controller.get_total_expenses(self.user_id)
        savings = income - expenses

        labels = ["Receitas", "Gastos", "Economia"]
        values = [income, expenses, savings]

        # Criar figura
        fig = Figure(figsize=(6, 3.2), dpi=100)
        fig.patch.set_facecolor("#F4F5F7")   # Cor moderna do fundo

        ax = fig.add_subplot(111)
        ax.set_facecolor("white")            # Caixa branca elegante

        # Cores modernas
        colors = ["#167A7A", "#B3261E", "#22AA22"]

        bars = ax.bar(labels, values, color=colors, edgecolor="#333", linewidth=1.3)

        # Título estilizado
        ax.set_title(
            "Resumo Financeiro Geral",
            fontsize=16,
            fontweight="bold",
            color="#1F2C38",
            pad=15
        )

        # Eixo Y
        ax.set_ylabel("Valor em R$", fontsize=12, color="#1F2C38")
        ax.tick_params(axis='y', colors="#1F2C38")

        # Grade suave
        ax.grid(axis="y", linestyle="--", alpha=0.3)
        
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        # Valores acima das barras
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + (height * 0.01),
                f"R$ {height:.2f}",
                ha="center",
                fontsize=10,
                color="#1F2C38",
                fontweight="bold"
            )

        # Renderizar no Tkinter
        chart = FigureCanvasTkAgg(fig, master=self.graphic_frame)
        chart.draw()
        chart.get_tk_widget().pack(fill="both", expand=True)