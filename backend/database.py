import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
         host="mysql",
         user="root",
        password="sathvika9490",
        database="employee_management"
    )