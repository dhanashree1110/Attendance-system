import mysql.connector

def get_connection():
    print("HOST =", "localhost")
    print("USER =", "attendance_user")
    print("PASSWORD =", "attendance123")
    print("DATABASE =", "attendance_system")

    return mysql.connector.connect(
        host="localhost",
        user="attendance_user",
        password="attendance123",
        database="attendance_system"
    )