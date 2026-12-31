
import os

# Import authentication functions
from auth import admin_exists, register_admin, login_admin
from export_csv import export_all_records

from report import reports_menu

# Import student functions
from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

# Import company functions
from company import (
    add_company,
    view_companies,
    search_company
)

# Import job functions
from job import (
    add_job,
    view_jobs
)

# Import application functions
from application import (
    apply_job,
    view_applications,
    update_status
)

# Import interview functions
from interview import (
    add_interview,
    view_interviews
)


# =====================================
# CLEAR SCREEN
# =====================================

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# =====================================
# HEADER
# =====================================

def header():

    clear_screen()

    print("=" * 55)
    print("                 CampusHire")
    print("       COLLEGE PLACEMENT MANAGEMENT SYSTEM")
    print("=" * 55)


# =====================================
# DISPLAY MENU
# =====================================

def show_menu(title, options):

    header()

    print(f"\n{title}")
    print("-" * 55)

    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")

    print("-" * 55)


# =====================================
# PAUSE SCREEN
# =====================================

def pause():

    input("\nPress Enter to continue...")


# =====================================
# STUDENT MANAGEMENT
# =====================================

def student_menu():

    while True:

        show_menu("STUDENT MANAGEMENT", [
            "Add Student",
            "View Students",
            "Search Student",
            "Update Student",
            "Delete Student",
            "Back to Admin Dashboard"
        ])

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")

        pause()


# =====================================
# COMPANY MANAGEMENT
# =====================================

def company_menu():

    while True:

        show_menu("COMPANY MANAGEMENT", [
            "Add Company",
            "View Companies",
            "Search Company",
            "Back to Admin Dashboard"
        ])

        choice = input("Enter your choice: ")

        if choice == "1":
            add_company()

        elif choice == "2":
            view_companies()

        elif choice == "3":
            search_company()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

        pause()


# =====================================
# JOB MANAGEMENT
# =====================================

def job_menu():

    while True:

        show_menu("JOB MANAGEMENT", [
            "Add Job",
            "View Jobs",
            "Back to Admin Dashboard"
        ])

        choice = input("Enter your choice: ")

        if choice == "1":
            add_job()

        elif choice == "2":
            view_jobs()

        elif choice == "3":
            break

        else:
            print("Invalid choice!")

        pause()


# =====================================
# APPLICATION MANAGEMENT
# =====================================




def application_menu():

    while True:

        show_menu("APPLICATION MANAGEMENT", [
            "View Applications",
            "Update Application Status",
            "Back to Admin Dashboard"
        ])

        choice = input("Enter your choice: ")

        if choice == "1":
            view_applications()

        elif choice == "2":
            update_status()

        elif choice == "3":
            break

        else:
            print("Invalid choice!")

        pause()

# =====================================
# INTERVIEW MANAGEMENT
# =====================================

def interview_menu():

    while True:

        show_menu("INTERVIEW MANAGEMENT", [
            "Add Interview",
            "View Interviews",
            "Back to Admin Dashboard"
        ])

        choice = input("Enter your choice: ")

        if choice == "1":
            add_interview()

        elif choice == "2":
            view_interviews()

        elif choice == "3":
            break

        else:
            print("Invalid choice!")

        pause()


# =====================================
# ADMIN DASHBOARD
# =====================================



def admin_dashboard():

    while True:

        clear_screen()
        header()

        print("\n========== CAMPUS HIRE ==========")
        print("         ADMIN DASHBOARD")
        print("=================================")

        print("1. Student Management")
        print("2. Company Management")
        print("3. Job Management")
        print("4. Application Management")
        print("5. Interview Management")
        print("6. Register Another Admin")
        print("7. Export All Records to CSV")
        print("8. Graphical Reports")
        print("9. Logout")

        print("=================================")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            student_menu()

        elif choice == "2":
            company_menu()

        elif choice == "3":
            job_menu()

        elif choice == "4":
            application_menu()

        elif choice == "5":
            interview_menu()

        elif choice == "6":
            register_admin()
            pause()

        elif choice == "7":
            print("\nExporting all records...")
            export_all_records()
            pause()

        elif choice == "8":
            reports_menu()

        elif choice == "9":
            print("\nLogging out successfully!")
            pause()
            break

        else:
            print("\nInvalid choice! Please try again.")
            pause()


# =====================================
# MAIN LOGIN SYSTEM
# =====================================

def main():

    # Check whether an admin account exists
    if not admin_exists():

        header()

        print("\nNo admin account found.")
        print("Please create your first admin account.\n")

        register_admin()
        pause()

        # Check again before allowing login
        if not admin_exists():
            print("\nAdmin registration failed. Please try again.")
            return

    # Login menu
    while True:

        show_menu("ADMIN LOGIN", [
            "Login",
            "Exit"
        ])

        choice = input("\nEnter your choice: ")

        if choice == "1":

            if login_admin():

                pause()

                # Open admin dashboard
                admin_dashboard()

        elif choice == "2":

            header()

            print("\nThank you for using CampusHire!")
            print("Application closed successfully.")

            break

        else:

            print("\nInvalid choice!")
            pause()


# =====================================
# START APPLICATION
# =====================================

if __name__ == "__main__":
    main()
