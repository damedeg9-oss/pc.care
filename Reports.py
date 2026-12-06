
import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

DB_NAME = "pc_care.db"

def load_reports():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]

        if "maintenance" not in tables:
            messagebox.showerror("Error", "Maintenance table not found!")
            conn.close()
            return

        cursor.execute("SELECT * FROM maintenance")
        records = cursor.fetchall()

        for item in report_table.get_children():
            report_table.delete(item)

        for record in records:
            report_table.insert("", END, values=record)

        conn.close()

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", str(e))


root = Tk()
root.title("PC Care - Maintenance Reports")
root.geometry("950x550")
root.configure(bg="#f0f4f8")

title = Label(
    root,
    text="PC CARE - MAINTENANCE REPORTS",
    font=("Arial", 20, "bold"),
    bg="#f0f4f8",
    fg="#17365D"
)
title.pack(pady=20)

columns = ("ID", "Computer", "Problem", "Maintenance", "Date", "Cost")

report_table = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for col in columns:
    report_table.heading(col, text=col)
    report_table.column(col, width=140)

report_table.pack(fill=BOTH, expand=True, padx=20, pady=20)

Button(
    root,
    text="Refresh Reports",
    command=load_reports,
    bg="#17365D",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)

load_reports()

root.mainloop()
