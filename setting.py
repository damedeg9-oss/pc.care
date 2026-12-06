
import tkinter as tk
from tkinter import messagebox
import sqlite3

DB_NAME = "pc_care.db"

APP_NAME = "PC Care Desktop Application"
APP_VERSION = "1.0.0"
DEVELOPER = "PC Care Development Team"

def check_database():
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.close()
        return "Database Connected Successfully"
    except sqlite3.Error as error:
        return f"Database Error: {error}"

def show_information():
    messagebox.showinfo(
        "About PC Care",
        f"{APP_NAME}\nVersion: {APP_VERSION}\nDeveloper: {DEVELOPER}"
    )

def show_database_status():
    messagebox.showinfo(
        "Database Status",
        check_database()
    )

root = tk.Tk()
root.title("PC Care - Settings")
root.geometry("600x450")
root.configure(bg="#f0f4f8")

title = tk.Label(
    root,
    text="PC CARE SETTINGS",
    font=("Arial", 22, "bold"),
    bg="#f0f4f8",
    fg="#17365D"
)
title.pack(pady=30)

tk.Label(
    root,
    text=f"Application: {APP_NAME}",
    font=("Arial", 12),
    bg="#f0f4f8"
).pack(pady=10)

tk.Label(
    root,
    text=f"Version: {APP_VERSION}",
    font=("Arial", 12),
    bg="#f0f4f8"
).pack(pady=10)

tk.Button(
    root,
    text="Check Database",
    command=show_database_status,
    width=25,
    bg="#17365D",
    fg="white"
).pack(pady=15)

tk.Button(
    root,
    text="About Application",
    command=show_information,
    width=25,
    bg="#198754",
    fg="white"
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    width=25,
    bg="#dc3545",
    fg="white"
).pack(pady=10)

root.mainloop()
