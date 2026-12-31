
from database import get_connection
from datetime import date

# Apply for Job
def apply_job():

    conn = get_connection()
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))
    jid = int(input("Enter Job ID: "))

    # Get student details
    cursor.execute(
        "SELECT department, cgpa, backlogs FROM Students WHERE student_id = %s",
        (sid,)
    )

    student = cursor.fetchone()

    # Get job details
    cursor.execute(
        """SELECT min_cgpa, allowed_backlogs,
                  eligible_departments, deadline
           FROM Jobs WHERE job_id = %s""",
        (jid,)
    )

    job = cursor.fetchone()

    if student is None or job is None:
        print("Student or Job not found!")

    else:

        department, cgpa, backlogs = student

        min_cgpa, allowed_backlogs, departments, deadline = job

        eligible = [
            d.strip().lower()
            for d in departments.split(",")
        ]

        if date.today() > deadline:
            print("Application deadline has passed!")

        elif cgpa < min_cgpa:
            print("Not Eligible: CGPA is too low!")

        elif backlogs > allowed_backlogs:
            print("Not Eligible: Backlogs exceed the limit!")

        elif department.lower() not in eligible:
            print("Not Eligible: Department not allowed!")

        else:

            try:
                cursor.execute(
                    """INSERT INTO Applications
                    (student_id, job_id, application_date)
                    VALUES (%s,%s,%s)""",
                    (sid, jid, date.today())
                )

                conn.commit()

                print("Application Submitted Successfully!")

            except Exception:
                conn.rollback()
                print("Already Applied or Invalid Application!")

    cursor.close()
    conn.close()


# View Applications
def view_applications():

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    SELECT a.application_id, s.name,
           j.job_title, a.status
    FROM Applications a
    JOIN Students s
    ON a.student_id = s.student_id
    JOIN Jobs j
    ON a.job_id = j.job_id
    """

    cursor.execute(sql)

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    conn.close()


# Update Application Status
def update_status():

    conn = get_connection()
    cursor = conn.cursor()

    aid = int(input("Enter Application ID: "))

    print("1. Applied")
    print("2. Shortlisted")
    print("3. Selected")
    print("4. Rejected")

    choice = input("Enter choice: ")

    status = {
        "1": "Applied",
        "2": "Shortlisted",
        "3": "Selected",
        "4": "Rejected"
    }

    if choice in status:

        cursor.execute(
            "UPDATE Applications SET status = %s WHERE application_id = %s",
            (status[choice], aid)
        )

        conn.commit()

        print("Application Status Updated!")

    else:
        print("Invalid Choice!")

    cursor.close()
    conn.close()
