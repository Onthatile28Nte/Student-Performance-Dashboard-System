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

    def get_grades(self, student_id):
        cursor = self.connection.cursor(as_dict=True)
        cursor.execute("""
            SELECT s.name, s.surname, s.grade_level,
                   g.grades_id, g.grade, g.total_points
            FROM Students s
            JOIN Grades g ON s.student_id = g.student_id
            WHERE s.student_id = %d
        """, (student_id,))
        return cursor.fetchall()

    def close(self):
        self.connection.close()