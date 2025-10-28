import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os


load_dotenv()
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = 'moon',
            database = 'movie_booking'
        )
        return conn
    except Error as err:
        print(f'# database connection failed {err}')
        return None
    

conn = get_db_connection()
chandu = conn.cursor()