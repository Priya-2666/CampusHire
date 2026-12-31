
from database import get_connection

# Add Job
def add_job():

    conn = get_connection()
    cursor = conn.cursor()

    cid = int(input("Enter Company ID: "))
    title = input("Enter Job Title: ")
    package = float(input("Enter Package (LPA): "))
    cgpa = float(input("Enter Minimum CGPA: "))
    backlogs = int(input("Enter Allowed Backlogs: "))
    departments = input("Eligible departments (comma separated): ")
    deadline = input("Enter Deadline (YYYY-MM-DD): ")

    sql = """
    INSERT INTO Jobs
    (company_id, job_title, package_lpa, min_cgpa,
    allowed_backlogs, eligible_departments, deadline)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        cid, title, package, cgpa,
        backlogs, departments, deadline
    )

    cursor.execute(sql, values)
    conn.commit()

    print("Job Added Successfully!")

    cursor.close()
    conn.close()


# View Jobs
def view_jobs():

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    SELECT j.job_id, c.company_name, j.job_title,
           j.package, j.min_cgpa, j.deadline
    FROM Jobs j
    JOIN Companies c
    ON j.company_id = c.company_id
    """

    cursor.execute(sql)

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    conn.close()
