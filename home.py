import customtkinter as ctk
import mysql.connector
from tkinter import messagebox

# Configure CustomTkinter appearance
ctk.set_appearance_mode("System")   # Options: "System", "Light", "Dark"
ctk.set_default_color_theme("blue") # Other themes: "green", "dark-blue"

# Database connection function
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # change this to your MariaDB username
        password="password",  # change this to your MariaDB password
        database="testdb"
    )

# Save data to database
def save_data():
    name = entry_name.get()
    email = entry_email.get()

    if name == "" or email == "":
        messagebox.showwarning("Warning", "Please fill in all fields")
        return

    try:
        db = connect_db()
        cursor = db.cursor()
        sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
        cursor.execute(sql, (name, email))
        db.commit()
        db.close()

        messagebox.showinfo("Success", "Data saved successfully!")
        entry_name.delete(0, "end")
        entry_email.delete(0, "end")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI App
app = ctk.CTk()
app.title("CustomTkinter + MariaDB")
app.geometry("400x250")

label_title = ctk.CTkLabel(
    app, text="User Registration Form",
    font=ctk.CTkFont(size=18, weight="bold")
)
label_title.pack(pady=20)

frame = ctk.CTkFrame(app)
frame.pack(pady=10, padx=20, fill="both", expand=True)

label_name = ctk.CTkLabel(frame, text="Name:")
label_name.grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_name = ctk.CTkEntry(frame, width=200)
entry_name.grid(row=0, column=1, padx=10, pady=10)

label_email = ctk.CTkLabel(frame, text="Email:")
label_email.grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_email = ctk.CTkEntry(frame, width=200)
entry_email.grid(row=1, column=1, padx=10, pady=10)

btn_save = ctk.CTkButton(app, text="Save Data", command=save_data)
btn_save.pack(pady=10)

app.mainloop()