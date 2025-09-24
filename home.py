import customtkinter as ctk
from PIL import Image

# ========== Main Application ==========
class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Personal Finance App")
        self.geometry("900x600")
        self.minsize(800, 500)

        # set theme
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("green")

        # configure layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= Sidebar =================
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=15, fg_color="#27ae60")
        self.sidebar.grid(row=0, column=0, sticky="nswe", padx=(10, 5), pady=10)

        # Load piggy icon
        try:
            self.icon_pig = ctk.CTkImage(light_image=Image.open("piggy.png"),
                                         dark_image=Image.open("piggy.png"),
                                         size=(40, 40))
        except:
            self.icon_pig = None

        # Logo
        self.logo = ctk.CTkLabel(self.sidebar, text=" Personal Finance", image=self.icon_pig,
                                 compound="left", font=ctk.CTkFont(size=22, weight="bold"),
                                 text_color="white")
        self.logo.pack(pady=(20, 40))

        # Menu Buttons
        btn_params = dict(height=50, width=200, font=ctk.CTkFont(size=16, weight="bold"))
        self.btn_login = ctk.CTkButton(self.sidebar, text="Login / Register", **btn_params, command=self.show_login)
        self.btn_add = ctk.CTkButton(self.sidebar, text="Add Expense / Income", **btn_params, command=self.show_add)
        self.btn_history = ctk.CTkButton(self.sidebar, text="History", **btn_params, command=self.show_history)
        self.btn_summary = ctk.CTkButton(self.sidebar, text="Summary", **btn_params, command=self.show_summary)
        self.btn_budget = ctk.CTkButton(self.sidebar, text="Budget", **btn_params, command=self.show_budget)

        for btn in [self.btn_login, self.btn_add, self.btn_history, self.btn_summary, self.btn_budget]:
            btn.pack(pady=8)

        # ================= Main Content =================
        self.content = ctk.CTkFrame(self, corner_radius=15, fg_color="transparent")
        self.content.grid(row=0, column=1, sticky="nswe", padx=(5,10), pady=10)

        # Show Home by default
        self.show_home()

    # ========== Page Switching ==========
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def create_card(self, text):
        card = ctk.CTkFrame(self.content, corner_radius=15, fg_color="#58d68d")
        card.pack(pady=20, padx=20, fill="both", expand=True)
        label = ctk.CTkLabel(card, text=text, font=ctk.CTkFont(size=22, weight="bold"),
                             text_color="white")
        label.pack(expand=True)
        return card

    def show_home(self):
        self.clear_content()
        self.create_card("🐷 Welcome to Personal Finance App")

    def show_login(self):
        self.clear_content()
        self.create_card("Login / Register Page")

    def show_add(self):
        self.clear_content()
        self.create_card("Add Expense / Income")

    def show_history(self):
        self.clear_content()
        self.create_card("Transaction History")

    def show_summary(self):
        self.clear_content()
        self.create_card("Summary")

    def show_budget(self):
        self.clear_content()
        self.create_card("Budget")


# ========== Run App ==========
if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()
