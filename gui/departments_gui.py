import tkinter as tk
from tkinter import ttk, messagebox

from app.database.departments_db import (
    get_departments,
    add_department,
    update_department,
    delete_department
)
def add_department_form():

    form = tk.Toplevel()
    form.title("Add Department")
    form.geometry("300x150")

    tk.Label(
        form,
        text="Department Name"
    ).pack(pady=10)

    name_entry = tk.Entry(form, width=30)
    name_entry.pack()

    def save_department():

        department_name = name_entry.get()

        if not department_name:
            messagebox.showwarning(
                "Warning",
                "Department name is required."
            )
            return

        add_department(department_name)

        messagebox.showinfo(
            "Success",
            "Department added successfully."
        )

        form.destroy()

    tk.Button(
        form,
        text="Save",
        command=save_department
    ).pack(pady=15)

def view_department_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a department first."
        )
        return

    values = tree.item(selected[0], "values")

    details = f"""
Department ID: {values[0]}
Department Name: {values[1]}
"""

    messagebox.showinfo(
        "Department Details",
        details
    )
def update_department_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a department first."
        )
        return

    values = tree.item(selected[0], "values")

    department_id = values[0]
    department_name = values[1]

    form = tk.Toplevel()
    form.title("Update Department")
    form.geometry("300x150")

    tk.Label(
        form,
        text="Department Name"
    ).pack(pady=10)

    name_entry = tk.Entry(form, width=30)
    name_entry.pack()

    name_entry.insert(0, department_name)

    def save_update():

        update_department(
        department_id,
        name_entry.get()
    )

        messagebox.showinfo(
            "Success",
            "Department updated successfully."
        )

        form.destroy()

    tk.Button(
        form,
        text="Save Changes",
        command=save_update
    ).pack(pady=15)

def delete_department_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a department first."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this department?"
    )

    if not confirm:
        return

    values = tree.item(selected[0], "values")

    department_id = values[0]

    delete_department(department_id)

    tree.delete(selected[0])

    messagebox.showinfo(
        "Success",
        "Department deleted successfully."
    )
def open_departments():

    departments = get_departments()

    window = tk.Toplevel()
    window.title("Departments")
    window.geometry("900x500")

    title = tk.Label(
        window,
        text="Department Management",
        font=("Arial", 16, "bold")
    )
    title.pack(pady=10)

    button_frame = tk.Frame(window)
    button_frame.pack(pady=10)

    search_frame = tk.Frame(window)
    search_frame.pack(pady=5)

    tk.Label(
        search_frame,
        text="Search Department:"
    ).pack(side="left")

    search_entry = tk.Entry(
        search_frame,
        width=30
    )
    search_entry.pack(side="left", padx=5)

    tree = ttk.Treeview(
        window,
        columns=("ID", "Department"),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Department", text="Department")

    tree.column("ID", width=100)
    tree.column("Department", width=300)

    def search_department():

        search_text = search_entry.get().strip().lower()

        if not search_text:
            messagebox.showwarning(
                "Warning",
                "Please enter a department name."
            )
            return

        for item in tree.get_children():

            values = tree.item(item, "values")

            department_name = str(values[1]).lower()

            if search_text in department_name:

                tree.selection_set(item)
                tree.focus(item)
                tree.see(item)

                return

        messagebox.showinfo(
            "Search",
            "Department not found."
        )

    tk.Button(
        search_frame,
        text="Search",
        command=search_department
    ).pack(side="left")

    tk.Button(
        button_frame,
        text="Add Department",
        width=15,
        command=add_department_form
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        button_frame,
        text="View Department",
        width=15,
        command=lambda: view_department_form(tree)
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        button_frame,
        text="Update Department",
        width=15,
        command=lambda: update_department_form(tree)
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        button_frame,
        text="Delete Department",
        width=15,
        command=lambda: delete_department_form(tree)
    ).grid(row=0, column=3, padx=5)

    tree.pack(fill="both", expand=True)

    for dept in departments:
        tree.insert(
            "",
            "end",
            values=(
                dept[0],
                dept[1]
            )
        )