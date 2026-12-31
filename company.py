
from database import get_connection

# Add Company
def add_company():

    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter company name: ")
    location = input("Enter location: ")
    industry = input("Enter industry: ")
    website = input("Enter website: ")

    sql = """
    INSERT INTO Companies
    (company_name, location, industry, website)
    VALUES (%s,%s,%s,%s)
    """

    values = (name, location, industry, website)

    cursor.execute(sql, values)
    conn.commit()

    print("Company Added Successfully!")

    cursor.close()
    conn.close()


# View Companies
def view_companies():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Companies")

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    conn.close()


# Search Company
def search_company():

    conn = get_connection()
    cursor = conn.cursor()

    cid = int(input("Enter Company ID: "))

    cursor.execute(
        "SELECT * FROM Companies WHERE company_id = %s",
        (cid,)
    )

    record = cursor.fetchone()

    if record:
        print(record)
    else:
        print("Company Not Found!")

    cursor.close()
    conn.close()
