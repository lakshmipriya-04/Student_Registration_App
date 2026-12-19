from flask import Flask, render_template, request, redirect, flash
import sqlite3
import os
app = Flask(__name__)
app.secret_key = os.environ.get(
    "SECRET_KEY", "student-registration-demo-key"
)
DATABASE = "students.db"
def create_table():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            department TEXT NOT NULL,
            year TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        department = request.form["department"]
        year = request.form["year"]
        if not all([name, email, phone, department, year]):
            flash("Please fill in all fields.")
            return redirect("/")
        conn = sqlite3.connect(DATABASE)
        conn.execute("""
            INSERT INTO students
            (name, email, phone, department, year)
            VALUES (?, ?, ?, ?, ?)
        """, (name, email, phone, department, year))
        conn.commit()
        conn.close()
        flash("Student registered successfully!")
        return redirect("/")
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template(
        "index.html",
        students=students
    )
@app.route("/health")
def health():
    return {"status": "running"}
create_table()
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )