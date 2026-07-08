import tkinter as tk
from tkinter import ttk, messagebox

from app.database.employees_db import (
    get_employees,
    add_employee,
    update_employee,
    delete_employee
)


def add_employee_form():                            

    form = tk.Toplevel()
    form.title("Add Employee")
    form.geometry("400x500")

    tk.Label(form, text="Employee Code").pack()
    code_entry = tk.Entry(form)
    code_entry.pack()

    tk.Label(form, text="Full Name").pack()
    name_entry = tk.Entry(form)
    name_entry.pack()

    tk.Label(form, text="Email").pack()
    email_entry = tk.Entry(form)
    email_entry.pack()

    tk.Label(form, text="Phone").pack()
    phone_entry = tk.Entry(form)
    phone_entry.pack()


    tk.Label(form, text="Department ID").pack()
    dept_entry = tk.Entry(form)
    dept_entry.pack()

    tk.Label(form, text="Shift ID").pack()
    shift_entry = tk.Entry(form)
    shift_entry.pack()
 
    tk.Label(form, text="Joining Date").pack()
    joining_entry = tk.Entry(form)
    joining_entry.pack()

    tk.Label(form, text="Status").pack()
    status_entry = tk.Entry(form)
    status_entry.pack()

   
    def save_employee():

        add_employee(
            code_entry.get(),
            name_entry.get(),
            email_entry.get(),
            phone_entry.get(),
            int(dept_entry.get()),
            int(shift_entry.get()),
            joining_entry.get(),
            status_entry.get()
        )

        form.destroy()

    tk.Button(
        form,
        text="Save Employee",
        command=save_employee
    ).pack(pady=20)


def update_employee_form(tree):

    selected = tree.selection()

    if not selected:
        print("Select an employee first")
        return

    values = tree.item(selected[0], "values")

    employee_id = values[0]

    form = tk.Toplevel()
    form.title("Update Employee")
    form.geometry("400x500")

    tk.Label(form, text="Employee Code").pack()
    code_entry = tk.Entry(form)
    code_entry.insert(0, values[1])
    code_entry.pack()

    tk.Label(form, text="Full Name").pack()
    name_entry = tk.Entry(form)
    name_entry.insert(0, values[2])
    name_entry.pack()

    tk.Label(form, text="Email").pack()
    email_entry = tk.Entry(form)
    email_entry.insert(0, values[3])
    email_entry.pack()

    tk.Label(form, text="Phone").pack()
    phone_entry = tk.Entry(form)
    phone_entry.insert(0, values[4])
    phone_entry.pack()        

    tk.Label(form, text="Department ID").pack()
    dept_entry = tk.Entry(form)
    dept_entry.pack()

    tk.Label(form, text="Shift ID").pack()
    shift_entry = tk.Entry(form)
    shift_entry.pack()

    tk.Label(form, text="Joining Date").pack()
    joining_entry = tk.Entry(form)
    joining_entry.pack() 

    tk.Label(form, text="Status").pack()
    status_entry = tk.Entry(form)
    status_entry.pack()     

    def save_update():

        update_employee(
            employee_id,
            code_entry.get(),
            name_entry.get(),
            email_entry.get(),
            phone_entry.get(),
            int(dept_entry.get()),
            int(shift_entry.get()),
            joining_entry.get(),
            status_entry.get()
        )

        form.destroy()


    tk.Button(
        form,
        text="Save Changes",
        command=save_update
    ).pack(pady=20)

def view_employee_form(tree):


    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an employee first."
        )
        return

    values = tree.item(selected[0], "values")

    details = f"""
Employee ID: {values[0]}
Employee Code: {values[1]}
Name: {values[2]}
Email: {values[3]}
Phone: {values[4]}
"""
    messagebox.showinfo(
    "Employee Details",
    details
)

def delete_employee_form(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an employee first."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this employee?"
    )

    if not confirm:
        return

    values = tree.item(selected[0], "values")

    employee_id = values[0]

    delete_employee(employee_id)

    tree.delete(selected[0])

    messagebox.showinfo(
        "Success",
        "Employee deleted successfully."
    )

def open_employees():


    employees = get_employees()

    employee_window = tk.Toplevel()

    employee_window.title("Employee Management")

    employee_window.geometry("1200x700")

    employee_window.configure(bg="#f8fafc")

    title = tk.Label(
    employee_window,
    text="Employee Management",
    font=("Segoe UI", 26, "bold"),
    fg="white",
      bg="#2c3e50",
    pady=15
)

    title.pack(fill="x")

    subtitle = tk.Label(
    employee_window,
    text="Manage employee records efficiently",
    font=("Segoe UI", 11),
    fg="white",
      bg="#2c3e50",
    pady=5
)

    subtitle.pack(fill="x", pady=(0,20))

    subtitle = tk.Label(
    employee_window,
    bg="#f4f6f9",
    fg="#64748b",
    font=("Segoe UI",11)
)

    subtitle.pack()

    title.pack(pady=10)

    button_frame = tk.Frame(
    employee_window,
    bg="#f8fafc"
)

    button_frame.pack(fill="x", padx=30)

    search_frame = tk.Frame(
    employee_window,
    bg="#f4f6f9"
)
    search_frame.pack(pady=5)

    # Employee Table
    tree = ttk.Treeview(
        employee_window,
        columns=(
            "ID",
            "Code",
            "Name",
            "Email",
            "Phone"
        ),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Code", text="Code")
    tree.heading("Name", text="Name")
    tree.heading("Email", text="Email")
    tree.heading("Phone", text="Phone")

    tree.column("ID", width=50)
    tree.column("Code", width=120)
    tree.column("Name", width=200)
    tree.column("Email", width=250)
    tree.column("Phone", width=150)

    for emp in employees:
            tree.insert(
                "",
                "end",
                values=(
                emp[0],
                emp[1],
                emp[2],
                emp[3],
                emp[4]
            )
        )

    # Search Function
    def search_employee():


        search_text = search_entry.get().strip().lower()

        if not search_text:
            return

        for item in tree.get_children():

            values = tree.item(item, "values")

            name = str(values[2]).lower()
            code = str(values[1]).lower()

            if search_text in name or search_text in code:

                tree.selection_set(item)
                tree.focus(item)
                tree.see(item)

                return

        messagebox.showinfo(
            "Search",
            "Employee not found."
        )

    # Search Widgets
    tk.Label(
        search_frame,
        text="Search Employee:"
    ).pack(side="left")

    search_entry = tk.Entry(
        search_frame,
        width=30
    )
    search_entry.pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Search",
        command=search_employee
    ).pack(side="left")

    # Buttons
    tk.Button(
        button_frame,
        text="Add Employee",
        width=15,
        command=add_employee_form
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        button_frame,
        text="View Employee",
        width=15,
        command=lambda: view_employee_form(tree)
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        button_frame,
        text="Update Employee",
        width=15,
        command=lambda: update_employee_form(tree)
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        button_frame,
        text="Delete Employee",
        width=15,
        command=lambda: delete_employee_form(tree)
    ).grid(row=0, column=3, padx=5)

    tree.pack(fill="both", expand=True)


