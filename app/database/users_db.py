from app.database.db_connection import get_connection


def update_user(user_id, username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE users SET username=%s WHERE user_id=%s",
        (username, user_id)
    )

    conn.commit()

    cursor.close()
    conn.close()

    print("User Updated")

    def get_users():
      conn = get_connection()
      cursor = conn.cursor()

      cursor.execute("SELECT * FROM users")

      users = cursor.fetchall()

      cursor.close()
      conn.close()

      return users