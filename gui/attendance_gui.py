import tkinter as tk
from tkinter import ttk, messagebox

from app.database.attendance_db import (
    get_attendance,
    add_attendance
)


def add_attendance_form():

    form = tk.Toplevel()
    form.title("Add Attendance")
    form.geometry("400x350")

    tk.Label(form, text="Employee ID").pack(pady=5)
    employee_entry = tk.Entry(form, width=30)
    employee_entry.pack()

    tk.Label(form, text="Attendance Date (YYYY-MM-DD)").pack(pady=5)
    date_entry = tk.Entry(form, width=30)
    date_entry.pack()

    tk.Label(form, text="Check In (HH:MM:SS)").pack(pady=5)
    checkin_entry = tk.Entry(form, width=30)
    checkin_entry.pack()

    tk.Label(form, text="Check Out (HH:MM:SS)").pack(pady=5)
    checkout_entry = tk.Entry(form, width=30)
    checkout_entry.pack()

    tk.Label(form, text="Status").pack(pady=5)
    status_combo = ttk.Combobox(
        form,
        values=[
            "Present",
            "Absent",
            "Half Day",
            "Leave"
        ],
        state="readonly"
    )
    status_combo.pack()

    def save_attendance():

        add_attendance(
            employee_entry.get(),
            date_entry.get(),
            checkin_entry.get(),
            checkout_entry.get(),
            status_combo.get()
        )

        messagebox.showinfo(
            "Success",
            "Attendance added successfully."
        )

        form.destroy()

    tk.Button(
        form,
        text="Save",
        command=save_attendance
    ).pack(pady=15)

def open_attendance():

    window = tk.Toplevel()
    window.title("Attendance Management")
    window.geometry("900x500")

    title = tk.Label(
        window,
        text="Attendance Management",
        font=("Arial", 16, "bold")
    )
    title.pack(pady=20)
    button_frame = tk.Frame(window)

    button_frame.pack(pady=10)

    tk.Button(
    button_frame,
    text="Add Attendance",
    width=15,
    command=add_attendance_form
).pack()