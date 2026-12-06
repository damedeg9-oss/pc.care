
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import sqlite3

from style import COLORS, FONTS, APP_NAME, APP_VERSION

# Application Window
root = tk.Tk()
root.title(APP_NAME)
root.geometry("1100x700")
root.minsize(900, 600)
root.configure(bg=COLORS["background"])

# Open other application files
def open_file(filename):
    if not os.path.exists(filename):
        messagebox.showerror(
            "File Not Found",
            f"{filename} does not exist!"
        )
        return

    try:
        subprocess.Popen([sys.executable, filename])
    except Exception as error:
        messagebox.showerror("Error", str(error))


# Count computers in database
def get_computer_count():
    try:
        conn = sqlite3.connect("pc_care.db")
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM computers")
        result = cursor.fetchone()[0]
        conn.close()
        return result
    except sqlite3.Error:
        return 0


# Header
header = tk.Frame(root, bg=COLORS["primary"], height=85)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="PC CARE",
    font=("Arial", 25, "bold"),
    bg=COLORS["primary"],
    fg="white"
).pack(side="left", padx=30)

tk.Label(
    header,
    text="Computer Maintenance Management System",
    font=("Arial", 11),
    bg=COLORS["primary"],
    fg="white"
).pack(side="right", padx=30)


# Main Layout
main_frame = tk.Frame(root, bg=COLORS["background"])
main_frame.pack(fill="both", expand=True)

# Sidebar
sidebar = tk.Frame(
    main_frame,
    bg=COLORS["sidebar"],
    width=230
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 12, "bold"),
    bg=COLORS["sidebar"],
    fg="white"
).pack(pady=25)


def menu_button(title, filename):
    tk.Button(
        sidebar,
        text=title,
        font=("Arial", 11, "bold"),
        bg=COLORS["sidebar"],
        fg="white",
        activebackground=COLORS["secondary"],
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=25,
        pady=14,
        command=lambda: open_file(filename)
    ).pack(fill="x", padx=8, pady=3)


menu_button("Dashboard", "main.py")
menu_button("Manage Computers", "manage_computers.py")
menu_button("Computer List", "computer_list.py")
menu_button("Maintenance", "maintenance.py")
menu_button("Reports", "Reports.py")
menu_button("Settings", "setting.py")

tk.Button(
    sidebar,
    text="Logout",
    font=("Arial", 11, "bold"),
    bg="#DC3545",
    fg="white",
    relief="flat",
    command=root.destroy
).pack(side="bottom", fill="x", padx=15, pady=20)


# Dashboard Content
content = tk.Frame(
    main_frame,
    bg=COLORS["background"]
)
content.pack(side="right", fill="both", expand=True, padx=30, pady=30)

tk.Label(
    content,
    text="Dashboard Overview",
    font=("Arial", 23, "bold"),
    bg=COLORS["background"],
    fg=COLORS["primary"]
).pack(anchor="w", pady=(0, 8))

tk.Label(
    content,
    text="Welcome to PC Care Management System",
    font=("Arial", 11),
    bg=COLORS["background"],
    fg="#555555"
).pack(anchor="w", pady=(0, 25))


# Statistics Cards
cards = tk.Frame(content, bg=COLORS["background"])
cards.pack(fill="x", pady=10)

def create_card(title, value, color):
    card = tk.Frame(
        cards,
        bg="white",
        highlightbackground="#D5DCE5",
        highlightthickness=1
    )
    card.pack(side="left", expand=True, fill="both", padx=8)

    tk.Label(
        card,
        text=title,
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#555555"
    ).pack(pady=(20, 8))

    value_label = tk.Label(
        card,
        text=value,
        font=("Arial", 25, "bold"),
        bg="white",
        fg=color
    )
    value_label.pack(pady=(0, 20))

    return value_label


computer_card = create_card(
    "Total Computers",
    str(get_computer_count()),
    "#2463A6"
)

maintenance_card = create_card(
    "Maintenance",
    "View Records",
    "#198754"
)

report_card = create_card(
    "Reports",
    "Available",
    "#D97706"
)


# Quick Actions
tk.Label(
    content,
    text="Quick Actions",
    font=("Arial", 17, "bold"),
    bg=COLORS["background"],
    fg=COLORS["primary"]
).pack(anchor="w", pady=(35, 15))

actions = [
    ("Add / Manage Computer", "manage_computers.py"),
    ("Record Maintenance", "maintenance.py"),
    ("View Reports", "Reports.py")
]

for title, filename in actions:
    tk.Button(
        content,
        text=title,
        font=("Arial", 11, "bold"),
        bg=COLORS["secondary"],
        fg="white",
        activebackground=COLORS["primary"],
        activeforeground="white",
        relief="flat",
        width=30,
        pady=12,
        command=lambda f=filename: open_file(f)
    ).pack(anchor="w", pady=6)


# Footer
footer = tk.Label(
    root,
    text=f"PC Care | Version {APP_VERSION} | Computer Maintenance System",
    font=("Arial", 9),
    bg=COLORS["primary"],
    fg="white",
    pady=10
)
footer.pack(fill="x")

root.mainloop()
