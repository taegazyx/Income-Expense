import customtkinter as ctk
from PIL import Image, ImageTk

# ========== Main Application ==========
class FinanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CashMate App")
        self.geometry("360x640")  # Mobile-like aspect ratio
        self.resizable(False, False) # Fixed size for mobile UI

        # Theme
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("green")

        # Container for all frames
        self.container = ctk.CTkFrame(self)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        # Initialize and store all page frames
        self.show_frame("MainMenuPage") # Start with the main menu

    def show_frame(self, page_name):
        """Show a specific page frame."""
        for frame in self.container.winfo_children():
            frame.destroy()
        
        if page_name == "MainMenuPage":
            frame = MainMenuPage(self.container, self)
        elif page_name == "HistoryPage":
            frame = GenericPage(self.container, "📜 Transaction History", self)
        elif page_name == "AddPage":
            frame = GenericPage(self.container, "➕ Add Expense / Income", self)
        elif page_name == "SummaryPage":
            frame = GenericPage(self.container, "📊 Summary", self)
        elif page_name == "BudgetPage":
            frame = GenericPage(self.container, "💰 Budget", self)
        elif page_name == "LoginPage":
            frame = GenericPage(self.container, "🔑 Login / Register", self)
        else:
            return  # Invalid page name

        self.frames[page_name] = frame
        frame.grid(row=0, column=0, sticky="nsew")
        frame.tkraise()

# --- Page Frames ---

class MainMenuPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent, fg_color="#c8e6c9")
        
        # App Header
        header_frame = ctk.CTkFrame(self, corner_radius=0, height=120, fg_color="#c8e6c9")
        header_frame.pack(side="top", fill="x")
        
        # Load piggy icon (ใหญ่ขึ้น)
        try:
            self.icon_pig = ctk.CTkImage(Image.open("piggy.png"), size=(100, 100))
        except:
            self.icon_pig = None

        bank_label = ctk.CTkLabel(
            header_frame, text="BANK",
            image=self.icon_pig, compound="top",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        bank_label.pack(pady=(15, 0))
        
        app_label = ctk.CTkLabel(header_frame, text="CashMate App", font=ctk.CTkFont(size=20))
        app_label.pack()

        # เมนูโค้งมน
        menu_frame = ctk.CTkFrame(
            self, fg_color="#e0ffe1",
            corner_radius=50,  # กรอบเมนูโค้งมน
            border_width=2, border_color="#1e8449"
        )
        menu_frame.pack(pady=40, padx=20, fill="x")

        btn_params = dict(
            height=50, width=250,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#1e8449", hover_color="#27ae60",
            corner_radius=25  # ปุ่มโค้งมน
        )

        # Buttons mapped to show specific pages
        btn_login = ctk.CTkButton(menu_frame, text="Login / Register", **btn_params, command=lambda: controller.show_frame("LoginPage"))
        btn_login.pack(pady=(20, 10))

        btn_add = ctk.CTkButton(menu_frame, text="Add Expense / Income", **btn_params, command=lambda: controller.show_frame("AddPage"))
        btn_add.pack(pady=10)

        btn_history = ctk.CTkButton(menu_frame, text="History", **btn_params, command=lambda: controller.show_frame("HistoryPage"))
        btn_history.pack(pady=10)

        btn_summary = ctk.CTkButton(menu_frame, text="Summary", **btn_params, command=lambda: controller.show_frame("SummaryPage"))
        btn_summary.pack(pady=10)
        
        btn_budget = ctk.CTkButton(menu_frame, text="Budget", **btn_params, command=lambda: controller.show_frame("BudgetPage"))
        btn_budget.pack(pady=(10, 20))

class GenericPage(ctk.CTkFrame):
    def __init__(self, parent, text, controller):
        ctk.CTkFrame.__init__(self, parent, fg_color="#c8e6c9")
        
        # App Header
        header_frame = ctk.CTkFrame(self, corner_radius=0, height=120, fg_color="#c8e6c9")
        header_frame.pack(side="top", fill="x")
        
        # Load piggy icon (ใหญ่ขึ้น)
        try:
            self.icon_pig = ctk.CTkImage(Image.open("piggy.png"), size=(100, 100))
        except:
            self.icon_pig = None
        
        bank_label = ctk.CTkLabel(
            header_frame, text="BANK",
            image=self.icon_pig, compound="top",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        bank_label.pack(pady=(15, 0))
        
        app_label = ctk.CTkLabel(header_frame, text="CashMate App", font=ctk.CTkFont(size=20))
        app_label.pack()

        # Content Card โค้งมน
        card = ctk.CTkFrame(
            self, corner_radius=50,  # การ์ดโค้งมน
            fg_color="#27ae60", border_width=3, border_color="#2ecc71"
        )
        card.pack(pady=40, padx=40, fill="both", expand=True)
        
        label = ctk.CTkLabel(card, text=text, font=ctk.CTkFont(size=28, weight="bold"), text_color="white")
        label.pack(expand=True)

        # Back button
        back_btn = ctk.CTkButton(
            self, text="Back to Home",
            command=lambda: controller.show_frame("MainMenuPage"),
            height=40, font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#1e8449", hover_color="#27ae60",
            corner_radius=20  # ปุ่ม back โค้งมนด้วย
        )
        back_btn.pack(side="bottom", pady=20)

# ========== Run App ==========
if __name__ == "__main__":
    app = FinanceApp()
    app.mainloop()
