import os
import pymssql
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        self.connection = pymssql.connect(
            server=os.getenv("DB_SERVER"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

    def get_students(self):
        cursor = self.connection.cursor(as_dict=True)
        cursor.execute("SELECT student_id, name, surname, date_of_birth, email_address, grade_level FROM Students")
        students = cursor.fetchall()
        return students

    def close(self):
        self.connection.close()