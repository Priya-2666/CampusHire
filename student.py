
from database import get_connection

# Add Student
def add_student():

    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter name: ")
    email = input("Enter email: ")
    department = input("Enter department: ")
    year = int(input("Enter graduation year: "))
    cgpa = float(input("Enter CGPA: "))
    backlogs = int(input("Enter backlogs: "))
    skills = input("Enter skills: ")

    sql = """
    INSERT INTO Students
    (name, email, department, graduation_year, cgpa, backlogs, skills)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    values = (name, email, department, year, cgpa, backlogs, skills)

    cursor.execute(sql, values)
    conn.commit()

    print("Student Added Successfully!")

    cursor.close()
    conn.close()


# View Students
def view_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Students")

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    conn.close()


# Search Student
def search_student():

    conn = get_connection()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))

    cursor.execute(
        "SELECT * FROM Students WHERE student_id = %s",
        (sid,)
    )

    record = cursor.fetchone()

    if record:
        print(record)
    else:
        print("Student Not Found!")

    cursor.close()
    conn.close()


# Update Student
def update_student():

    conn = get_connection()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))
    cgpa = float(input("Enter New CGPA: "))

    cursor.execute(
        "UPDATE Students SET cgpa = %s WHERE student_id = %s",
        (cgpa, sid)
    )

    conn.commit()

    print("Student Updated Successfully!")

    cursor.close()
    conn.close()


# Delete Student
def delete_student():

    conn = get_connection()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM Students WHERE student_id = %s",
        (sid,)
    )

    conn.commit()

    print("Student Deleted Successfully!")

    cursor.close()
    conn.close()
