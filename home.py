import customtkinter as ctk
from PIL import Image

# ========== Main Application ==========
class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Personal Finance App")
        self.geometry("900x600")

        # set theme
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("green")   # GREEN THEME

        # set background color (main window)
        self.configure(fg_color="#2ecc71")  # << bright green background

        # configure layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar (menu)
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color="#27ae60")
        self.sidebar.grid(row=0, column=0, sticky="nswe")

        # Load icon image (piggy bank)
        try:
            self.icon_pig = ctk.CTkImage(light_image=Image.open("piggy.png"),
                                         dark_image=Image.open("piggy.png"),
                                         size=(40, 40))
        except:
            self.icon_pig = None  # fallback if no image

        # Logo / Title
        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="Main Menu",
            image=self.icon_pig,
            compound="left",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="white"
        )
        self.logo.pack(pady=20)

        # Buttons with bigger size
        self.btn_login = ctk.CTkButton(self.sidebar, text="Login / Register",
                                       height=50, width=200,
                                       font=ctk.CTkFont(size=16, weight="bold"),
                                       command=self.show_login)
        self.btn_login.pack(pady=10)

        self.btn_add = ctk.CTkButton(self.sidebar, text="Add Expense / Income",
                                     height=50, width=200,
                                     font=ctk.CTkFont(size=16, weight="bold"),
                                     command=self.show_add)
        self.btn_add.pack(pady=10)

        self.btn_history = ctk.CTkButton(self.sidebar, text="History",
                                         height=50, width=200,
                                         font=ctk.CTkFont(size=16, weight="bold"),
                                         command=self.show_history)
        self.btn_history.pack(pady=10)

        self.btn_summary = ctk.CTkButton(self.sidebar, text="Summary",
                                         height=50, width=200,
                                         font=ctk.CTkFont(size=16, weight="bold"),
                                         command=self.show_summary)
        self.btn_summary.pack(pady=10)

        self.btn_budget = ctk.CTkButton(self.sidebar, text="Budget",
                                        height=50, width=200,
                                        font=ctk.CTkFont(size=16, weight="bold"),
                                        command=self.show_budget)
        self.btn_budget.pack(pady=10)

        # Main content area (green background too)
        self.content = ctk.CTkFrame(self, corner_radius=10, fg_color="#58d68d")
        self.content.grid(row=0, column=1, sticky="nswe", padx=10, pady=10)

        self.show_home()

    # ========== Page Switching ==========
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="🐷 Welcome to Personal Finance App",
                             font=ctk.CTkFont(size=22, weight="bold"),
                             text_color="white")
        label.pack(pady=50)

    def show_login(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Login / Register Page",
                             font=ctk.CTkFont(size=20, weight="bold"),
                             text_color="white")
        label.pack(pady=20)

    def show_add(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Add Expense / Income",
                             font=ctk.CTkFont(size=20, weight="bold"),
                             text_color="white")
        label.pack(pady=20)

    def show_history(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Transaction History",
                             font=ctk.CTkFont(size=20, weight="bold"),
                             text_color="white")
        label.pack(pady=20)

    def show_summary(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Summary",
                             font=ctk.CTkFont(size=20, weight="bold"),
                             text_color="white")
        label.pack(pady=20)

    def show_budget(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Budget",
                             font=ctk.CTkFont(size=20, weight="bold"),
                             text_color="white")
        label.pack(pady=20)


# ========== Run App ==========
if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()