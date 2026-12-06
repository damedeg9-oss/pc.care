
import tkinter as tk
from tkinter import messagebox
import os
import subprocess
import sys

USERNAME = os.environ.get("PC_CARE_USERNAME")
PASSWORD = os.environ.get("PC_CARE_PASSWORD")

def login():
    user = username_entry.get()
    password = password_entry.get()

    if not USERNAME or not PASSWORD:
        messagebox.showerror(
            "Login Not Configured",
            "Set PC_CARE_USERNAME and PC_CARE_PASSWORD before starting PC Care."
        )
        return

    if user == USERNAME and password == PASSWORD:
        messagebox.showinfo("Success", "Welcome to PC Care!")
        root.destroy()
        subprocess.Popen([sys.executable, "main.py"])
    else:
        messagebox.showerror(
            "Login Failed",
            "Incorrect username or password!"
        )

root = tk.Tk()
root.title("PC Care - Login")
root.geometry("500x400")
root.configure(bg="#eef2f7")
root.resizable(False, False)

tk.Label(
    root,
    text="PC CARE",
    font=("Arial", 28, "bold"),
    bg="#eef2f7",
    fg="#17365D"
).pack(pady=25)

tk.Label(
    root,
    text="Admin Login",
    font=("Arial", 16, "bold"),
    bg="#eef2f7"
).pack(pady=10)

tk.Label(root, text="Username", bg="#eef2f7").pack()
username_entry = tk.Entry(root, font=("Arial", 12), width=30)
username_entry.pack(pady=8)

tk.Label(root, text="Password", bg="#eef2f7").pack()
password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=30,
    show="*"
)
password_entry.pack(pady=8)

tk.Button(
    root,
    text="LOGIN",
    font=("Arial", 12, "bold"),
    bg="#17365D",
    fg="white",
    width=20,
    command=login
).pack(pady=25)

root.mainloop()
