from flask import (
    Flask, render_template, request,
    redirect, session, flash,
    send_file, Response
)
import sqlite3
import csv
import os

app = Flask(__name__)
app.secret_key = "student-db-secret"

DB_NAME = "students.db"

# ---------------- USERS ----------------
USERS = {
    "Admin": {"password": "admin@st", "role": "admin"},
    "User": {"password": "user@st", "role": "user"}
}

# ---------------- DB ----------------
def get_db():
    return sqlite3.connect(DB_NAME)

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in USERS and USERS[username]["password"] == password:
            session["username"] = username
            session["role"] = USERS[username]["role"]
            flash("Login successful!")
            return redirect("/dashboard")
        else:
            flash("Invalid username or password")

    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "role" not in session:
        return redirect("/")

    role = session["role"]

    # ---------- ADMIN ----------
    if role == "admin":
        return render_template("admin_home.html")

    # ---------- USER ----------
    db = get_db()
    cur = db.cursor()

    q = request.args.get("q", "").strip()

    if q:
        cur.execute("""
            SELECT * FROM students
            WHERE roll_no LIKE ?
               OR name LIKE ?
               OR batch LIKE ?
               OR course LIKE ?
        """, (f"%{q}%", f"%{q}%", f"%{q}%", f"%{q}%"))
    else:
        cur.execute("SELECT * FROM students")

    students = cur.fetchall()
    return render_template("user_dashboard.html", students=students, search=q)

# ---------------- ADMIN PAGES ----------------
@app.route("/add_student")
def add_student_page():
    return render_template("add_student.html")

@app.route("/delete_student")
def delete_student_page():
    return render_template("delete_student.html")

@app.route("/modify_student")
def modify_student_page():
    return render_template("modify_student.html")

# ---------------- ADD ----------------
@app.route("/add", methods=["POST"])
def add_student():
    db = get_db()
    db.execute("""
        INSERT INTO students (roll_no, name, batch, age, course)
        VALUES (?, ?, ?, ?, ?)
    """, (
        request.form["roll"],
        request.form["name"],
        request.form["batch"],
        request.form["age"],
        request.form["course"]
    ))
    db.commit()
    flash("Student added successfully!")
    return redirect("/dashboard")

# ---------------- DELETE ----------------
@app.route("/delete", methods=["POST"])
def delete_student():
    db = get_db()
    db.execute("""
        DELETE FROM students
        WHERE roll_no=? AND name=? AND course=?
    """, (
        request.form["roll"],
        request.form["name"],
        request.form["course"]
    ))
    db.commit()
    flash("Student deleted successfully!")
    return redirect("/dashboard")

# ---------------- MODIFY ----------------
@app.route("/modify", methods=["POST"])
def modify_student():
    db = get_db()
    db.execute("""
        UPDATE students
        SET batch=?, age=?, course=?
        WHERE roll_no=? AND name=?
    """, (
        request.form["batch"],
        request.form["age"],
        request.form["course"],
        request.form["roll"],
        request.form["name"]
    ))
    db.commit()
    flash("Student details updated!")
    return redirect("/dashboard")

# ---------------- EXPORT ----------------
@app.route("/export")
def export_to_excel():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    def generate():
        yield "Roll No,Name,Batch,Age,Course\n"
        for r in rows:
            yield f"{r[0]},{r[1]},{r[2]},{r[3]},{r[4]}\n"

    return Response(
        generate(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=students.csv"}
    )

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully!")
    return redirect("/")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    if not os.path.exists(DB_NAME):
        db = get_db()
        db.execute("""
            CREATE TABLE students (
                roll_no TEXT PRIMARY KEY,
                name TEXT,
                batch TEXT,
                age INTEGER,
                course TEXT
            )
        """)
        db.commit()

    app.run(debug=True)
