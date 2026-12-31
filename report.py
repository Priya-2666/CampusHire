
import os
import matplotlib.pyplot as plt
from database import get_connection


# Folder to save graphs
REPORT_FOLDER = "CampusHire_Reports"

os.makedirs(REPORT_FOLDER, exist_ok=True)


# 1. Application Status Report
def application_status_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM Applications
        GROUP BY status
    """)

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    if not records:
        print("No application records found!")
        return

    statuses = [row[0] for row in records]
    counts = [row[1] for row in records]

    plt.figure(figsize=(7, 5))

    plt.pie(
        counts,
        labels=statuses,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Campus Hire - Application Status Report")

    plt.savefig(
        os.path.join(REPORT_FOLDER, "application_status.png")
    )

    plt.show()
    plt.close()


# 2. Department-wise Student Report
def department_student_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT department, COUNT(*)
        FROM Students
        GROUP BY department
        ORDER BY COUNT(*) DESC
    """)

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    if not records:
        print("No student records found!")
        return

    departments = [row[0] for row in records]
    counts = [row[1] for row in records]

    plt.figure(figsize=(8, 5))

    plt.bar(departments, counts)

    plt.title("Campus Hire - Department-wise Students")
    plt.xlabel("Department")
    plt.ylabel("Number of Students")

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        os.path.join(REPORT_FOLDER, "department_students.png")
    )

    plt.show()
    plt.close()


# Menu for graphical reports
def reports_menu():

    while True:

        print("\n======= GRAPHICAL REPORTS =======")
        print("1. Application Status Report")
        print("2. Department-wise Student Report")
        print("3. Generate All Reports")
        print("4. Back to Dashboard")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            application_status_report()

        elif choice == "2":
            department_student_report()

        elif choice == "3":
            application_status_report()
            department_student_report()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")
