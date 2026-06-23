# db.py
import psycopg2
from psycopg2 import OperationalError

def get_connection():
    try:
        return psycopg2.connect(
            dbname="skillconnect",
            user="postgres",
            password="newpassword",  
            host="localhost",
            port="5432"
        )
    except OperationalError as e:
        print("Database connection error:", e)
        return None

def get_cursor(conn):
    return conn.cursor() if conn else None
