
import tkinter as tk
from database import connect_db

root = tk.Tk()
root.title("PC Care - Dashboard")
root.geometry("1100x700")
root.configure(bg="#F1F5F9")

# Header
header = tk.Frame(root, bg="#142D4E", height=90)
header.pack(fill="x")

tk.Label(
    header,
    text="PC CARE MANAGEMENT SYSTEM",
    font=("Arial", 23, "bold"),
    bg="#142D4E",
    fg="white"
).pack(pady=25)

# Get database statistics
conn = connect_db()
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM computers")
total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM computers WHERE status='Working'")
working = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM computers WHERE status='Under Repair'")
repair = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM computers WHERE status='Needs Maintenance'")
maintenance = cursor.fetchone()[0]

conn.close()

# Dashboard title
tk.Label(
    root,
    text="Dashboard Overview",
    font=("Arial", 24, "bold"),
    bg="#F1F5F9",
    fg="#142D4E"
).pack(anchor="w", padx=30, pady=25)

# Statistics cards
cards = tk.Frame(root, bg="#F1F5F9")
cards.pack(fill="x", padx=20)

def create_card(title, number, color):
    card = tk.Frame(
        cards,
        bg="white",
        width=220,
        height=150,
        highlightbackground=color,
        highlightthickness=2
    )
    card.pack(side="left", padx=10, pady=10, expand=True, fill="both")
    card.pack_propagate(False)

    tk.Label(
        card,
        text=title,
        font=("Arial", 13, "bold"),
        bg="white",
        fg="#475569"
    ).pack(pady=(25, 10))

    tk.Label(
        card,
        text=str(number),
        font=("Arial", 30, "bold"),
        bg="white",
        fg=color
    ).pack()

create_card("Total Computers", total, "#2563EB")
create_card("Working", working, "#16A34A")
create_card("Under Repair", repair, "#DC2626")
create_card("Needs Maintenance", maintenance, "#D97706")

# Welcome section
tk.Label(
    root,
    text="Welcome to PC Care!",
    font=("Arial", 22, "bold"),
    bg="#F1F5F9",
    fg="#142D4E"
).pack(pady=50)

tk.Label(
    root,
    text="Computer Maintenance and Troubleshooting Management System",
    font=("Arial", 13),
    bg="#F1F5F9",
    fg="#475569"
).pack()

root.mainloop()
