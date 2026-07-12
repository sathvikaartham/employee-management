import os
import mysql.connector


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQLHOST", "mysql"),
        port=int(os.getenv("MYSQLPORT", 3306)),
        user=os.getenv("MYSQLUSER", "root"),
        password=os.getenv("MYSQLPASSWORD", "sathvika9490"),
        database=os.getenv("MYSQLDATABASE", "employee_management")
    )