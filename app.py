from flask import Flask, render_template
from database import Database

app = Flask(__name__)

@app.route("/")
def index():
    db = Database()
    students = db.get_students()
    db.close()
    return render_template("index.html", students=students)

@app.route("/student/<int:student_id>")
def student_detail(student_id):
    db = Database()
    grades = db.get_grades(student_id)
    db.close()
    return render_template("student.html", grades=grades, student_id=student_id)

if __name__ == "__main__":
    app.run(debug=True)