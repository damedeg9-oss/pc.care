
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db

root = tk.Tk()
root.title("PC Care - Manage Computers")
root.geometry("1100x650")
root.configure(bg="#F1F5F9")

selected_id = None

tk.Label(
    root,
    text="Manage Computers",
    font=("Arial", 24, "bold"),
    bg="#F1F5F9",
    fg="#142D4E"
).pack(pady=15)

columns = ("ID", "Name", "Brand", "Model",
           "Processor", "RAM", "Storage", "Status")

table = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=125)

table.pack(fill="both", expand=True, padx=15, pady=10)

form = tk.Frame(root, bg="#F1F5F9")
form.pack(pady=10)

fields = ["Name", "Brand", "Model",
          "Processor", "RAM", "Storage"]

entries = {}

for i, field in enumerate(fields):
    tk.Label(form, text=field, bg="#F1F5F9").grid(
        row=0, column=i, padx=5
    )
    entry = tk.Entry(form, width=14)
    entry.grid(row=1, column=i, padx=5)
    entries[field] = entry

status = tk.StringVar(value="Working")

tk.OptionMenu(
    form, status, "Working",
    "Needs Maintenance", "Under Repair"
).grid(row=1, column=6, padx=5)


def load_data():
    for item in table.get_children():
        table.delete(item)

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM computers")

    for record in cursor.fetchall():
        table.insert("", "end", values=record)

    conn.close()


def select_computer(event):
    global selected_id

    selected = table.selection()
    if not selected:
        return

    data = table.item(selected[0], "values")
    selected_id = data[0]

    values = data[1:7]

    for field, value in zip(fields, values):
        entries[field].delete(0, tk.END)
        entries[field].insert(0, value)

    status.set(data[7])


def update_computer():
    if not selected_id:
        messagebox.showwarning("Warning", "Select a computer first!")
        return

    values = [entries[f].get() for f in fields]

    if not values[0] or not values[1]:
        messagebox.showwarning("Warning", "Name and Brand are required!")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE computers
        SET computer_name=?, brand=?, model=?,
            processor=?, ram=?, storage=?, status=?
        WHERE id=?
    """, (*values, status.get(), selected_id))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Computer updated!")
    load_data()


def delete_computer():
    if not selected_id:
        messagebox.showwarning("Warning", "Select a computer first!")
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this computer?"
    )

    if confirm:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM computers WHERE id=?",
            (selected_id,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Computer deleted!")
        load_data()
        clear_form()


def clear_form():
    global selected_id
    selected_id = None

    for entry in entries.values():
        entry.delete(0, tk.END)

    status.set("Working")
    table.selection_remove(table.selection())


table.bind("<<TreeviewSelect>>", select_computer)

buttons = tk.Frame(root, bg="#F1F5F9")
buttons.pack(pady=15)

tk.Button(
    buttons, text="UPDATE COMPUTER",
    command=update_computer,
    bg="#2563EB", fg="white", padx=15, pady=10
).pack(side="left", padx=10)

tk.Button(
    buttons, text="DELETE COMPUTER",
    command=delete_computer,
    bg="#DC2626", fg="white", padx=15, pady=10
).pack(side="left", padx=10)

tk.Button(
    buttons, text="CLEAR",
    command=clear_form,
    bg="#475569", fg="white", padx=15, pady=10
).pack(side="left", padx=10)

load_data()
root.mainloop()
