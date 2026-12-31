
import bcrypt
from database import get_connection


# Check whether an admin account already exists
def admin_exists():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT COUNT(*) FROM Users WHERE role = %s",
            ("admin",)
        )

        result = cursor.fetchone()

        return result[0] > 0

    finally:
        cursor.close()
        conn.close()


# Register a new admin
def register_admin():

    print("\n========== ADMIN REGISTRATION ==========")

    username = input("Enter username: ").strip()

    if not username:
        print("Username cannot be empty!")
        return False

    password = input("Enter password: ")

    if not password:
        print("Password cannot be empty!")
        return False

    confirm_password = input("Confirm password: ")

    if not confirm_password:
        print("Confirm password cannot be empty!")
        return False

    if password != confirm_password:
        print("Passwords do not match!")
        return False

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Check whether username already exists
        cursor.execute(
            "SELECT user_id FROM Users WHERE username = %s",
            (username,)
        )

        if cursor.fetchone():
            print("Username already exists!")
            return False

        # Hash password
        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Insert admin into database
        cursor.execute(
            """
            INSERT INTO Users (username, password, role)
            VALUES (%s, %s, %s)
            """,
            (username, hashed_password, "admin")
        )

        conn.commit()

        print("\nAdmin registered successfully!")
        return True

    except Exception as e:
        conn.rollback()
        print("Registration error:", e)
        return False

    finally:
        cursor.close()
        conn.close()


# Admin login with input validation
def login_admin():

    print("\n========== ADMIN LOGIN ==========")

    username = input("Enter username: ").strip()

    if not username:
        print("Username cannot be empty!")
        return False

    password = input("Enter password: ")

    if not password:
        print("Password cannot be empty!")
        return False

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT password
            FROM Users
            WHERE username = %s AND role = %s
            """,
            (username, "admin")
        )

        user = cursor.fetchone()

        if user and bcrypt.checkpw(
            password.encode("utf-8"),
            user[0].encode("utf-8")
        ):
            print("\nLogin successful!")
            return True

        print("\nIncorrect username or password!")
        return False

    except Exception as e:
        print("Login error:", e)
        return False

    finally:
        cursor.close()
        conn.close()
