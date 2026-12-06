import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


def load_computers():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, computer_name FROM computers")
    records = cursor.fetchall()
    conn.close()

    computer_box["values"] = [
        f"{record[0]} - {record[1]}" for record in records
    ]


def save_maintenance():
    computer = computer_box.get()

    if not computer:
        messagebox.showwarning("Warning", "Please select a computer!")
        return

    computer_id = computer.split(" - ")[0]
    date = date_entry.get()
    maintenance_type = type_box.get()
    technician = technician_entry.get()
    description = description_text.get("1.0", tk.END).strip()
    cost = cost_entry.get()
    status = status_box.get()

    if not date or not maintenance_type or not technician:
        messagebox.showwarning("Warning", "Fill all required fields!")
        return

    try:
        cost_value = float(cost) if cost else 0
    except ValueError:
        messagebox.showerror("Error", "Cost must be a number!")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO maintenance
        (computer_id, maintenance_date, maintenance_type,
         technician, description, cost, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        computer_id, date, maintenance_type,
        technician, description, cost_value, status
    ))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Maintenance saved successfully!")

    date_entry.delete(0, tk.END)
    technician_entry.delete(0, tk.END)
    description_text.delete("1.0", tk.END)
    cost_entry.delete(0, tk.END)

    show_records()


def show_records():
    for item in records_table.get_children():
        records_table.delete(item)

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT maintenance.id, computers.computer_name,
               maintenance.maintenance_date,
               maintenance.maintenance_type,
               maintenance.technician,
               maintenance.cost,
               maintenance.status
        FROM maintenance
        JOIN computers
        ON maintenance.computer_id = computers.id
        ORDER BY maintenance.id DESC
    """)

    for row in cursor.fetchall():
        records_table.insert("", tk.END, values=row)

    conn.close()


root = tk.Tk()
root.title("PC Care - Maintenance Management")
root.geometry("1000x700")
root.configure(bg="#f0f2f5")

title = tk.Label(
    root,
    text="PC CARE - MAINTENANCE MANAGEMENT",
    font=("Arial", 20, "bold"),
    bg="#17365D",
    fg="white",
    pady=15
)
title.pack(fill="x")

form = tk.Frame(root, bg="white", padx=20, pady=20)
form.pack(fill="x", padx=20, pady=15)

tk.Label(form, text="Select Computer:", bg="white").grid(
    row=0, column=0, sticky="w", pady=7
)
computer_box = ttk.Combobox(form, width=30, state="readonly")
computer_box.grid(row=0, column=1, padx=10, pady=7)

tk.Label(form, text="Date (YYYY-MM-DD):", bg="white").grid(
    row=1, column=0, sticky="w", pady=7
)
date_entry = tk.Entry(form, width=33)
date_entry.grid(row=1, column=1, padx=10, pady=7)

tk.Label(form, text="Maintenance Type:", bg="white").grid(
    row=2, column=0, sticky="w", pady=7
)
type_box = ttk.Combobox(
    form,
    values=["Cleaning", "Hardware Repair", "Software Update",
            "Troubleshooting", "Other"],
    width=30
)
type_box.grid(row=2, column=1, padx=10, pady=7)

tk.Label(form, text="Technician:", bg="white").grid(
    row=3, column=0, sticky="w", pady=7
)
technician_entry = tk.Entry(form, width=33)
technician_entry.grid(row=3, column=1, padx=10, pady=7)

tk.Label(form, text="Cost:", bg="white").grid(
    row=4, column=0, sticky="w", pady=7
)
cost_entry = tk.Entry(form, width=33)
cost_entry.grid(row=4, column=1, padx=10, pady=7)

tk.Label(form, text="Status:", bg="white").grid(
    row=5, column=0, sticky="w", pady=7
)
status_box = ttk.Combobox(
    form,
    values=["Pending", "In Progress", "Completed"],
    width=30
)
status_box.grid(row=5, column=1, padx=10, pady=7)
status_box.set("Pending")

tk.Label(form, text="Description:", bg="white").grid(
    row=6, column=0, sticky="nw", pady=7
)
description_text = tk.Text(form, width=33, height=4)
description_text.grid(row=6, column=1, padx=10, pady=7)

save_button = tk.Button(
    form,
    text="SAVE MAINTENANCE",
    command=save_maintenance,
    bg="#17365D",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=8
)
save_button.grid(row=7, column=1, sticky="w", pady=10)

tk.Label(
    root,
    text="Maintenance Records",
    font=("Arial", 15, "bold"),
    bg="#f0f2f5"
).pack(pady=5)

columns = (
    "ID", "Computer", "Date", "Type",
    "Technician", "Cost", "Status"
)

records_table = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=10
)

for column in columns:
    records_table.heading(column, text=column)
    records_table.column(column, width=120)

records_table.pack(fill="both", expand=True, padx=20, pady=10)

load_computers()
show_records()

root.mainloop()