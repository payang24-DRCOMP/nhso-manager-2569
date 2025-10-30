import os
import mysql.connector
from mysql.connector import Error

def get_conn():
    try:
        return mysql.connector.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DB")
        )
    except Error as e:
        raise RuntimeError(f"MySQL Error: {e}")