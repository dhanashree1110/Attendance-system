from app.database.db_connection import get_connection

def add_employee(
    employee_code,
    full_name,
    email,
    phone,
    department_id,
    shift_id,
    joining_date,
    status
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO employees
    (
        employee_code,
        full_name,
        email,
        phone,
        department_id,
        shift_id,
        joining_date,
        status
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(
        query,
        (
            employee_code,
            full_name,
            email,
            phone,
            department_id,
            shift_id,
            joining_date,
            status
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    print("Employee Added Successfully")


def get_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    cursor.close()
    conn.close()

    return employees

def update_employee(
    employee_id,
    employee_code,
    full_name,
    email,
    phone,
    department_id,
    shift_id,
    joining_date,
    status
):  
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE employees
    SET
        employee_code = %s,
        full_name = %s,
        email = %s,
        phone = %s,
        department_id = %s,
        shift_id = %s,
        joining_date = %s,
        status = %s
    WHERE employee_id = %s
    """

    cursor.execute(
        query,
        (
            employee_code,
            full_name,
            email,
            phone,
            department_id,
            shift_id,
            joining_date,
            status,
            employee_id
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    print("Employee Updated Successfully")


def delete_employee(employee_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    DELETE FROM employees
    WHERE employee_id = %s
    """

    cursor.execute(
        query,
        (employee_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    print("Employee Deleted Successfully")