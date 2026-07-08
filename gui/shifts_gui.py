import tkinter as tk
from tkinter import ttk, messagebox

from app.database.shifts_db import (
    get_shifts,
    add_shift,
    update_shift,
    delete_shift
)

def add_shift_form():

    form = tk.Toplevel()
    form.title("Add Shift")
    form.geometry("350x250")

    tk.Label(
        form,
        text="Shift Name"
    ).pack(pady=5)

    name_entry = tk.Entry(form, width=30)
    name_entry.pack()

    tk.Label(
        form,
        text="Start Time (HH:MM:SS)"
    ).pack(pady=5)

    start_entry = tk.Entry(form, width=30)
    start_entry.pack()

    tk.Label(
        form,
        text="End Time (HH:MM:SS)"
    ).pack(pady=5)

    end_entry = tk.Entry(form, width=30)
    end_entry.pack()

    def save_shift():

        shift_name = name_entry.get()
        start_time = start_entry.get()
        end_time = end_entry.get()

        if not shift_name:
            messagebox.showwarning(
                "Warning",
                "Shift name is required."
            )
            return

        add_shift(
            shift_name,
            start_time,
            end_time
        )

        messagebox.showinfo(
            "Success",
            "Shift added successfully."
        )

        form.destroy()

    tk.Button(
        form,
        text="Save",
        command=save_shift
    ).pack(pady=15)
def view_shift_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a shift first."
        )
        return

    values = tree.item(selected[0], "values")

    details = f"""
Shift ID: {values[0]}
Shift Name: {values[1]}
Start Time: {values[2]}
End Time: {values[3]}
"""

    messagebox.showinfo(
        "Shift Details",
        details
    )
def update_shift_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a shift first."
        )
        return

    values = tree.item(selected[0], "values")

    shift_id = values[0]
    shift_name = values[1]
    start_time = values[2]
    end_time = values[3]

    form = tk.Toplevel()
    form.title("Update Shift")
    form.geometry("350x250")

    tk.Label(
        form,
        text="Shift Name"
    ).pack(pady=5)

    name_entry = tk.Entry(form, width=30)
    name_entry.pack()
    name_entry.insert(0, shift_name)

    tk.Label(
        form,
        text="Start Time (HH:MM:SS)"
    ).pack(pady=5)

    start_entry = tk.Entry(form, width=30)
    start_entry.pack()
    start_entry.insert(0, start_time)

    tk.Label(
        form,
        text="End Time (HH:MM:SS)"
    ).pack(pady=5)

    end_entry = tk.Entry(form, width=30)
    end_entry.pack()
    end_entry.insert(0, end_time)

    def save_update():

        update_shift(
            shift_id,
            name_entry.get(),
            start_entry.get(),
            end_entry.get()
        )

        messagebox.showinfo(
            "Success",
            "Shift updated successfully."
        )

        form.destroy()

    tk.Button(
        form,
        text="Save Changes",
        command=save_update
    ).pack(pady=15)
def delete_shift_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a shift first."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this shift?"
    )

    if not confirm:
        return

    values = tree.item(selected[0], "values")

    shift_id = values[0]

    delete_shift(shift_id)

    tree.delete(selected[0])

    messagebox.showinfo(
        "Success",
        "Shift deleted successfully."
    )


def open_shifts():

    shifts = get_shifts()

    window = tk.Toplevel()
    window.title("Shift Management")
    window.geometry("900x500")

    title = tk.Label(
        window,
        text="Shift Management",
        font=("Arial", 16, "bold")
    )
    title.pack(pady=10)

    button_frame = tk.Frame(window)
    button_frame.pack(pady=10)

    tk.Button(
    button_frame,
    text="Add Shift",
    width=15,
    command=add_shift_form
).grid(row=0, column=0, padx=5)
    
    tk.Button(
    button_frame,
    text="View Shift",
    width=15,
    command=lambda: view_shift_form(tree)

).grid(row=0, column=1, padx=5)
    tk.Button(
    button_frame,
    text="Update Shift",
    width=15,
    command=lambda: update_shift_form(tree)
).grid(row=0, column=2, padx=5)
    
    tk.Button(
    button_frame,
    text="Delete Shift",
    width=15,
    command=lambda: delete_shift_form(tree)
).grid(row=0, column=3, padx=5)

    tree = ttk.Treeview(
        window,
        columns=(
            "ID",
            "Shift Name",
            "Start Time",
            "End Time"
        ),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Shift Name", text="Shift Name")
    tree.heading("Start Time", text="Start Time")
    tree.heading("End Time", text="End Time")

    tree.column("ID", width=80)
    tree.column("Shift Name", width=200)
    tree.column("Start Time", width=150)
    tree.column("End Time", width=150)

    tree.pack(fill="both", expand=True)

    for shift in shifts:

        tree.insert(
            "",
            "end",
            values=(
                shift[0],
                shift[1],
                shift[2],
                shift[3]
            )
        )