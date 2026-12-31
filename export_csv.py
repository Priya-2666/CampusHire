
import csv
import os
from database import get_connection


def export_all_records():

    folder = "CampusHire_Export"

    # Create folder if it does not exist
    os.makedirs(folder, exist_ok=True)

    conn = get_connection()
    cursor = conn.cursor()

    tables = [
        "Students",
        "Companies",
        "Jobs",
        "Applications",
        "Interviews",
        "Users"
    ]

    try:
        for table in tables:

            # Fetch all records
            cursor.execute(f"SELECT * FROM `{table}`")

            records = cursor.fetchall()

            # Get column names
            columns = [col[0] for col in cursor.description]

            filename = os.path.join(
                folder, table.lower() + ".csv"
            )

            # Write records into CSV
            with open(
                filename, "w", newline="", encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file)

                writer.writerow(columns)
                writer.writerows(records)

            print(f"{table} exported successfully!")

        print("\nAll records exported successfully!")
        print("Folder:", folder)

    except Exception as e:
        print("Export error:", e)

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    export_all_records()
