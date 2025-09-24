import customtkinter as ctk
import mysql.connector
from tkinter import messagebox

# ========== Database Connection ==========
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # change to your MariaDB username
        password="password",  # change to your MariaDB password
        database="finance_app"
    )

# ========== Main Application ==========
class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Personal Finance App")
        self.geometry("800x500")

        # configure grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar (menu)
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nswe")

        self.logo = ctk.CTkLabel(self.sidebar, text="Main Menu", font=ctk.CTkFont(size=18, weight="bold"))
        self.logo.pack(pady=20)

        self.btn_login = ctk.CTkButton(self.sidebar, text="Login / Register", command=self.show_login)
        self.btn_login.pack(pady=10)

        self.btn_add = ctk.CTkButton(self.sidebar, text="Add Expense / Income", command=self.show_add)
        self.btn_add.pack(pady=10)

        self.btn_history = ctk.CTkButton(self.sidebar, text="History", command=self.show_history)
        self.btn_history.pack(pady=10)

        self.btn_summary = ctk.CTkButton(self.sidebar, text="Summary", command=self.show_summary)
        self.btn_summary.pack(pady=10)

        self.btn_budget = ctk.CTkButton(self.sidebar, text="Budget", command=self.show_budget)
        self.btn_budget.pack(pady=10)

        # Main content area
        self.content = ctk.CTkFrame(self, corner_radius=10)
        self.content.grid(row=0, column=1, sticky="nswe", padx=10, pady=10)

        self.current_page = None
        self.show_home()

    # ========== Page Switching ==========
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Welcome to Personal Finance App",
                             font=ctk.CTkFont(size=20, weight="bold"))
        label.pack(pady=50)

    def show_login(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Login / Register Page", font=ctk.CTkFont(size=18))
        label.pack(pady=20)

        # Example form
        entry_user = ctk.CTkEntry(self.content, placeholder_text="Username")
        entry_user.pack(pady=5)
        entry_pass = ctk.CTkEntry(self.content, placeholder_text="Password", show="*")
        entry_pass.pack(pady=5)

        btn_login = ctk.CTkButton(self.content, text="Login")
        btn_login.pack(pady=5)

        btn_register = ctk.CTkButton(self.content, text="Register")
        btn_register.pack(pady=5)

    def show_add(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Add Expense / Income", font=ctk.CTkFont(size=18))
        label.pack(pady=20)

        entry_amount = ctk.CTkEntry(self.content, placeholder_text="Amount")
        entry_amount.pack(pady=5)

        entry_desc = ctk.CTkEntry(self.content, placeholder_text="Description")
        entry_desc.pack(pady=5)

        btn_expense = ctk.CTkButton(self.content, text="Add Expense")
        btn_expense.pack(pady=5)

        btn_income = ctk.CTkButton(self.content, text="Add Income")
        btn_income.pack(pady=5)

    def show_history(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Transaction History", font=ctk.CTkFont(size=18))
        label.pack(pady=20)

    def show_summary(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Summary", font=ctk.CTkFont(size=18))
        label.pack(pady=20)

    def show_budget(self):
        self.clear_content()
        label = ctk.CTkLabel(self.content, text="Budget", font=ctk.CTkFont(size=18))
        label.pack(pady=20)


# ========== Run App ==========
if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()