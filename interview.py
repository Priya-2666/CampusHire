
from database import get_connection

# Add Interview
def add_interview():

    conn = get_connection()
    cursor = conn.cursor()

    aid = int(input("Enter Application ID: "))
    round_name = input("Enter Round Name: ")
    interview_date = input("Enter Date (YYYY-MM-DD): ")
    result = input("Enter Result (Pending/Passed/Failed): ")
    remarks = input("Enter Remarks: ")

    sql = """
    INSERT INTO Interviews
    (application_id, round_name, interview_date, result, remarks)
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (aid, round_name, interview_date, result, remarks)

    cursor.execute(sql, values)
    conn.commit()

    print("Interview Added Successfully!")

    cursor.close()
    conn.close()


# View Interviews
def view_interviews():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Interviews")

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    conn.close()
