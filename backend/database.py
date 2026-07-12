import os
import mysql.connector

def get_db_connection():
    print("MYSQLHOST =", os.getenv("MYSQLHOST"))
    print("MYSQLPORT =", os.getenv("MYSQLPORT"))
    print("MYSQLUSER =", os.getenv("MYSQLUSER"))
    print("MYSQLPASSWORD =", os.getenv("MYSQLPASSWORD"))
    print("MYSQLDATABASE =", os.getenv("MYSQLDATABASE"))

    return mysql.connector.connect(
        host=os.getenv("MYSQLHOST"),
        port=int(os.getenv("MYSQLPORT")),
        user=os.getenv("MYSQLUSER"),
        password=os.getenv("MYSQLPASSWORD"),
        database=os.getenv("MYSQLDATABASE")
    )