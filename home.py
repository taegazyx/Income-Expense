import customtkinter as ctk

# ตั้งค่าธีม
ctk.set_appearance_mode("light")  # "dark" หรือ "light"
ctk.set_default_color_theme("blue")  # "green", "dark-blue"

class ExpenseApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("แอพบันทึกรายรับ - รายจ่าย")
        self.geometry("900x600")

        # ====== สร้างโครงหลัก ======
        self.grid_columnconfigure(1, weight=1)

        # --- Sidebar ---
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nswe")

        self.sidebar_label = ctk.CTkLabel(self.sidebar, text="เมนูหลัก", font=ctk.CTkFont(size=20, weight="bold"))
        self.sidebar_label.pack(pady=20)

        # ปุ่มเมนู
        self.menu_buttons = {
            "ล็อคอิน": self.show_login,
            "ลงทะเบียน": self.show_register,
            "ดูย้อนหลัง": self.show_history,
            "รายรับรายจ่าย": self.show_transactions,
            "โปรไฟล์": self.show_profile,
            "หน้าสรุปผล": self.show_summary,
            "การตั้งงบ": self.show_budget
        }

        for text, command in self.menu_buttons.items():
            btn = ctk.CTkButton(self.sidebar, text=text, command=command)
            btn.pack(pady=10, fill="x")

        # --- Content ---
        self.content = ctk.CTkFrame(self, corner_radius=10)
        self.content.grid(row=0, column=1, sticky="nswe", padx=20, pady=20)

        self.content_label = ctk.CTkLabel(self.content, text="ยินดีต้อนรับสู่ แอพบันทึกรายรับ - รายจ่าย",
                                          font=ctk.CTkFont(size=22, weight="bold"))
        self.content_label.pack(pady=40)

    # ====== ฟังก์ชันเปลี่ยนหน้า ======
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า ล็อคอิน", font=("Arial", 20)).pack(pady=20)

    def show_register(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า ลงทะเบียน", font=("Arial", 20)).pack(pady=20)

    def show_history(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า ดูย้อนหลัง", font=("Arial", 20)).pack(pady=20)

    def show_transactions(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า รายรับ - รายจ่าย", font=("Arial", 20)).pack(pady=20)

    def show_profile(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า โปรไฟล์", font=("Arial", 20)).pack(pady=20)

    def show_summary(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า สรุปผล", font=("Arial", 20)).pack(pady=20)

    def show_budget(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="หน้า ตั้งงบ", font=("Arial", 20)).pack(pady=20)


if __name__ == "__main__":
    app = ExpenseApp()
    app.mainloop()
