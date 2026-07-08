from app.database.db_connection import get_connection


def get_departments():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM departments")

    departments = cursor.fetchall()

    cursor.close()
    conn.close()

    return departments


def add_department(name):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO departments (department_name)
    VALUES (%s)
    """

    cursor.execute(query, (name,))

    conn.commit()

    cursor.close()
    conn.close()


def update_department(department_id, name):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE departments
    SET department_name = %s
    WHERE department_id = %s
    """

    cursor.execute(query, (name, department_id))

    conn.commit()

    cursor.close()
    conn.close()


def delete_department(department_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    DELETE FROM departments
    WHERE department_id = %s
    """

    cursor.execute(query, (department_id,))

    conn.commit()

    cursor.close()
    conn.close()