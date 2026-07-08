from app.database.db_connection import get_connection

print("Using:", get_connection)

try:
    conn = get_connection()
    print("Database Connected Successfully")
    conn.close()
except Exception as e:
    print("Connection Failed:")
    print(repr(e))