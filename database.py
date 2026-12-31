
import mysql.connector

def get_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Priya@123",
        database="CollegePlacement"
    )

    return conn
