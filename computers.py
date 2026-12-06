
import tkinter as tk
from tkinter import messagebox
from database import connect_db

def save_computer():
    name = name_entry.get()
    brand = brand_entry.get()
    model = model_entry.get()
    processor = processor_entry.get()
    ram = ram_entry.get()
    storage = storage_entry.get()
    status = status_box.get()

    if not name or not brand:
        messagebox.showwarning(
            "Warning",
            "Computer Name and Brand are required!"
        )
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO computers
        (computer_name, brand, model, processor, ram, storage, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, brand, model, processor, ram, storage, status))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Computer saved successfully!")

    for entry in entries:
        entry.delete(0, tk.END)

def open_computers():
    global name_entry, brand_entry
    global model_entry, processor_entry
    global ram_entry, storage_entry
    global status_box, entries

    root = tk.Tk()
    root.title("PC Care - Computer Registration")
    root.geometry("650x650")
    root.configure(bg="#F1F5F9")

    tk.Label(
        root,
        text="Computer Registration",
        font=("Arial", 23, "bold"),
        bg="#F1F5F9",
        fg="#142D4E"
    ).pack(pady=20)

    form = tk.Frame(root, bg="#F1F5F9")
    form.pack(pady=10)

    fields = [
        "Computer Name",
        "Brand",
        "Model",
        "Processor",
        "RAM",
        "Storage"
    ]

    entries = []

    for field in fields:
        tk.Label(
            form,
            text=field,
            font=("Arial", 12),
            bg="#F1F5F9"
        ).pack(anchor="w")

        entry = tk.Entry(form, width=40, font=("Arial", 12))
        entry.pack(pady=5)
        entries.append(entry)

    name_entry, brand_entry, model_entry, processor_entry, ram_entry, storage_entry = entries

    tk.Label(
        form,
        text="Computer Status",
        bg="#F1F5F9"
    ).pack(anchor="w")

    status_box = tk.StringVar(value="Working")

    tk.OptionMenu(
        form,
        status_box,
        "Working",
        "Needs Maintenance",
        "Under Repair"
    ).pack(anchor="w", pady=5)

    tk.Button(
        root,
        text="SAVE COMPUTER",
        font=("Arial", 13, "bold"),
        bg="#142D4E",
        fg="white",
        command=save_computer,
        padx=20,
        pady=10
    ).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    open_computers()
