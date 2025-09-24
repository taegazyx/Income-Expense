import customtkinter as ctk
from PIL import Image, ImageTk

# ========== Main Application ==========
class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Incomes-Expense App")
        self.geometry("1100x650")
        self.minsize(900, 600)

        # Theme
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("green")

        # Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= Sidebar =================
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color="#1e8449")
        self.sidebar.grid(row=0, column=0, sticky="nswe")
        self.sidebar.grid_rowconfigure(6, weight=1)  # push footer down

        # Load piggy icon
        try:
            self.icon_pig = ctk.CTkImage(Image.open("piggy.png"), size=(45, 45))
        except:
            self.icon_pig = None

        # Logo
        self.logo = ctk.CTkLabel(self.sidebar, text=" Personal Finance", image=self.icon_pig,
                                 compound="left", font=ctk.CTkFont(size=20, weight="bold"),
                                 text_color="white")
        self.logo.pack(pady=(20,30))

        # Buttons with icon-like effect
        btn_params = dict(height=55, width=220, font=ctk.CTkFont(size=16, weight="bold"),
                          fg_color="#27ae60", hover_color="#2ecc71")
        self.btn_login = ctk.CTkButton(self.sidebar, text="Login / Register", **btn_params,
                                       command=self.show_login)
        self.btn_add = ctk.CTkButton(self.sidebar, text="Add Expense / Income", **btn_params,
                                     command=self.show_add)
        self.btn_history = ctk.CTkButton(self.sidebar, text="History", **btn_params,
                                         command=self.show_history)
        self.btn_summary = ctk.CTkButton(self.sidebar, text="Summary", **btn_params,
                                         command=self.show_summary)
        self.btn_budget = ctk.CTkButton(self.sidebar, text="Budget", **btn_params,
                                        command=self.show_budget)

        for btn in [self.btn_login, self.btn_add, self.btn_history, self.btn_summary, self.btn_budget]:
            btn.pack(pady=10)

        # Footer
        self.footer = ctk.CTkLabel(self.sidebar, text="© 2025 FinanceApp", font=ctk.CTkFont(size=12))
        self.footer.pack(side="bottom", pady=20)

        # ================= Main Content =================
        self.content = ctk.CTkFrame(self, corner_radius=20, fg_color="#145a32")
        self.content.grid(row=0, column=1, sticky="nswe", padx=(10,10), pady=10)
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

        self.show_home()

    # ========== Page Switching ==========
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def create_card(self, text, emoji=""):
        card = ctk.CTkFrame(self.content, corner_radius=20, fg_color="#27ae60", border_width=3, border_color="#2ecc71")
        card.pack(pady=40, padx=40, fill="both", expand=True)
        label = ctk.CTkLabel(card, text=f"{emoji} {text}", font=ctk.CTkFont(size=28, weight="bold"),
                             text_color="white")
        label.pack(expand=True)
        return card

    def show_home(self):
        self.clear_content()
        self.create_card("Welcome to Personal Finance App", "🐷")

    def show_login(self):
        self.clear_content()
        self.create_card("Login / Register Page", "🔑")

    def show_add(self):
        self.clear_content()
        self.create_card("Add Expense / Income", "➕")

    def show_history(self):
        self.clear_content()
        self.create_card("Transaction History", "📜")

    def show_summary(self):
        self.clear_content()
        self.create_card("Summary", "📊")

    def show_budget(self):
        self.clear_content()
        self.create_card("Budget", "💰")

# ========== Run App ==========
if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()
