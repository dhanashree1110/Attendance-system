from .db_connection import get_connection



def add_attendance(
    employee_id,
    attendance_date,
    check_in,
    check_out,
    status
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO attendance
        (
            employee_id,
            attendance_date,
            check_in,
            check_out,
            status
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            employee_id,
            attendance_date,
            check_in,
            check_out,
            status
        )
    )

    conn.commit()
    conn.close()


def get_attendance():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM attendance
        ORDER BY attendance_id
    """)

    data = cursor.fetchall()

    conn.close()

    return data