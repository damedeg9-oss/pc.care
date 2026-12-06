
import tkinter as tk
from tkinter import ttk
from database import connect_db

def load_computers():
    for item in table.get_children():
        table.delete(item)

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM computers")
    records = cursor.fetchall()

    for record in records:
        table.insert("", tk.END, values=record)

    conn.close()

root = tk.Tk()
root.title("PC Care - Computer List")
root.geometry("1100x600")
root.configure(bg="#F1F5F9")

tk.Label(
    root,
    text="Registered Computers",
    font=("Arial", 24, "bold"),
    bg="#F1F5F9",
    fg="#142D4E"
).pack(pady=20)

columns = (
    "ID", "Name", "Brand", "Model",
    "Processor", "RAM", "Storage", "Status"
)

table = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for column in columns:
    table.heading(column, text=column)
    table.column(column, width=125)

table.pack(fill="both", expand=True, padx=20, pady=20)

tk.Button(
    root,
    text="REFRESH LIST",
    command=load_computers,
    bg="#142D4E",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=10
).pack(pady=10)

load_computers()

root.mainloop()
