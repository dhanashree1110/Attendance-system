from .db_connection import get_connection


def get_shifts():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM shifts
        ORDER BY shift_id
    """)
    
    data = cursor.fetchall()

    conn.close()

    return data


def add_shift(
    shift_name,
    start_time,
    end_time
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO shifts
        (
            shift_name,
            start_time,
            end_time
        )
        VALUES
        (%s,%s,%s)
        """,
        (
            shift_name,
            start_time,
            end_time
        )
    )

    conn.commit()
    conn.close()


def update_shift(
    shift_id,
    shift_name,
    start_time,
    end_time
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE shifts
        SET
            shift_name=%s,
            start_time=%s,
            end_time=%s
        WHERE shift_id=%s
        """,
        (
            shift_name,
            start_time,
            end_time,
            shift_id
        )
    )

    conn.commit()
    conn.close()


def delete_shift(
    shift_id
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM shifts
        WHERE shift_id=%s
        """,
        (shift_id,)
    )

    conn.commit()
    conn.close()