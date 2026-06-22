from flask import Flask, render_template
from database import Database

app = Flask(__name__)

@app.route("/")
def index():
    db = Database()
    students = db.get_students()
    db.close()
    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)