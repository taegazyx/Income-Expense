import customtkinter as ctk

# Theme settings
ctk.set_appearance_mode("light")  # "dark" or "light"
ctk.set_default_color_theme("green")  # "green", "dark-blue"

class ExpenseApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Income & Expense Tracker")
        self.geometry("900x600")

        # ====== Main Layout ======
        self.grid_columnconfigure(1, weight=1)  # ให้ content ขยายได้
        self.grid_rowconfigure(0, weight=1)     # ให้ sidebar ขยายเต็มความสูง

        # --- Sidebar ---
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color="#2e2e2e")  # กำหนดสีพื้น Sidebar
        self.sidebar.grid(row=0, column=0, sticky="nswe")

        self.sidebar_label = ctk.CTkLabel(
            self.sidebar,
            text="Main Menu",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="white"
        )
        self.sidebar_label.pack(pady=25)

        # Menu buttons
        self.menu_buttons = {
            "Login": self.show_login,
            "Register": self.show_register,
            "History": self.show_history,
            "Transactions": self.show_transactions,
            "Profile": self.show_profile,
            "Summary": self.show_summary,
            "Budget": self.show_budget
        }

        for text, command in self.menu_buttons.items():
            btn = ctk.CTkButton(
                master=self.sidebar,
                text=text,
                command=command,
                corner_radius=15,
                height=60,   # ปุ่มสูงใหญ่
                font=ctk.CTkFont(size=18, weight="bold")
            )
            btn.pack(pady=12, padx=20, fill="x")  # ปุ่มกว้างเต็ม Sidebar

        # --- Content ---
        self.content = ctk.CTkFrame(self, corner_radius=10, fg_color="#f0f0f0")
        self.content.grid(row=0, column=1, sticky="nswe", padx=20, pady=20)

        self.content_label = ctk.CTkLabel(
            self.content,
            text="Welcome to the Income & Expense Tracker App",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.content_label.pack(pady=40)

    # ====== Functions to Switch Pages ======
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Login Page", font=("Arial", 20)).pack(pady=20)

    def show_register(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Register Page", font=("Arial", 20)).pack(pady=20)

    def show_history(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="History Page", font=("Arial", 20)).pack(pady=20)

    def show_transactions(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Transactions Page", font=("Arial", 20)).pack(pady=20)

    def show_profile(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Profile Page", font=("Arial", 20)).pack(pady=20)

    def show_summary(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Summary Page", font=("Arial", 20)).pack(pady=20)

    def show_budget(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Budget Page", font=("Arial", 20)).pack(pady=20)


if __name__ == "__main__":
    app = ExpenseApp()
    app.mainloop()
