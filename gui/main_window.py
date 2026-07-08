from gui.attendance_gui import open_attendance
from gui.shifts_gui import open_shifts
from gui.departments_gui import open_departments
import tkinter as tk
from tkinter import ttk
from gui.employees_gui import open_employees

root = tk.Tk()

root.title("Attendance Management System")
root.geometry("1200x700")
root.configure(bg="#ecf0f1")
# Sidebar
sidebar = tk.Frame(
    root,
    bg="#2c3e50",
    width=260
)

sidebar.pack(
    side="left",
    fill="y"
)
sidebar.pack_propagate(False)

logo = tk.Label(
    sidebar,
    text="AMS",
    font=("Segoe UI", 28, "bold"),
    bg="#2c3e50",
    fg="white"
)

logo.pack(pady=(30, 5))

system_name = tk.Label(
    sidebar,
    text="Attendance\nManagement System",
    font=("Segoe UI", 11),
    bg="#2c3e50",
    fg="white",
    justify="center"
)

system_name.pack(pady=(0, 30))
dashboard_btn = tk.Button(
    sidebar,
    text="Dashboard",
    font=("Segoe UI", 11),
    bg="#34495e",
    fg="white",
    bd=0,
    width=25,
    pady=10
)
dashboard_btn.pack(pady=2)

employees_btn = tk.Button(
    sidebar,
    text="Employees",
    font=("Segoe UI", 11),
    bg="#2c3e50",
    fg="white",
    bd=0,
    width=25,
    pady=10,
    command=open_employees
)
employees_btn.pack(pady=2)

departments_btn = tk.Button(
    sidebar,
    text="Departments",
    font=("Segoe UI", 11),
    bg="#2c3e50",
    fg="white",
    bd=0,
    width=25,
    pady=10,
    command=open_departments
)
departments_btn.pack(pady=2)

shifts_btn = tk.Button(
    sidebar,
    text="Shifts",
    font=("Segoe UI", 11),
    bg="#2c3e50",
    fg="white",
    bd=0,
    width=25,
    pady=10,
    command=open_shifts
)
shifts_btn.pack(pady=2)

attendance_btn = tk.Button(
    sidebar,
    text="Attendance",
    font=("Segoe UI", 11),
    bg="#2c3e50",
    fg="white",
    bd=0,
    width=25,
    pady=10,
    command=open_attendance
)
attendance_btn.pack(pady=2)

# Main Content Area
content = tk.Frame(
    root,
    bg="#ecf0f1"
)

content.pack(
    side="right",
    fill="both",
    expand=True
)
top_header = tk.Frame(
    content,
    bg="white",
    height=110,
    bd=1,
    relief="solid"
)

top_header.pack(fill="x")
top_header.pack_propagate(False)
left_header = tk.Frame(
    top_header,
    bg="white"
)

left_header.pack(
    side="left",
    padx=25,
    pady=15
)
right_header = tk.Frame(
    top_header,
    bg="white"
)

right_header.pack(
    side="right",
    padx=25,
    pady=25
)

icon_box = tk.Label(
    left_header,
   text="AMS",
font=("Segoe UI", 12, "bold"),
width=4,
height=2,
    bg="#2563eb",
    fg="white",
  
)

icon_box.pack(
    side="left",
    padx=(0, 15)
)
text_frame = tk.Frame(
    left_header,
    bg="white"
)

text_frame.pack(side="left")

title_label = tk.Label(
    text_frame,
    text="Attendance Management",
    font=("Segoe UI", 20, "bold"),
    bg="white",
    fg="#1e293b"
)

title_label.pack(anchor="w")

subtitle_label = tk.Label(
    text_frame,
    text="Manage and track employee attendance records",
    font=("Segoe UI", 11),
    bg="white",
    fg="#64748b"
)

subtitle_label.pack(anchor="w")
main_panel = tk.Frame(
    content,
    bg="white",
    bd=1,
    relief="solid"
)

main_panel.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)
panel_title = tk.Label(
    main_panel,
    text="Attendance Records",
    font=("Segoe UI", 18, "bold"),
    bg="white",
    fg="#1e293b"
)

panel_title.pack(
    anchor="nw",
    padx=20,
    pady=(20, 5)
)
panel_subtitle = tk.Label(
    main_panel,
    text="View and manage employee attendance",
    font=("Segoe UI", 10),
    bg="white",
    fg="#64748b"
)

panel_subtitle.pack(
    anchor="nw",
    padx=20
)
table_frame = tk.Frame(
    main_panel,
    bg="white"
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)
attendance_table = ttk.Treeview(
    table_frame,
    columns=(
        "ID",
        "Employee ID",
        "Date",
        "Check In",
        "Check Out",
        "Status"
    ),
    show="headings"
)
attendance_table.heading("ID", text="ID")
attendance_table.heading("Employee ID", text="Employee ID")
attendance_table.heading("Date", text="Date")
attendance_table.heading("Check In", text="Check In")
attendance_table.heading("Check Out", text="Check Out")
attendance_table.heading("Status", text="Status")
attendance_table.column("ID", width=80)

attendance_table.column("Employee ID", width=120)
attendance_table.column("Date", width=120)
attendance_table.column("Check In", width=120)
attendance_table.column("Check Out", width=120)
attendance_table.column("Status", width=120)
attendance_table.pack(
    fill="both",
    expand=True
)



root.mainloop()