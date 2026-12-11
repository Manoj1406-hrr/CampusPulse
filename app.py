from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)

import os

DATABASE = os.environ.get("DATABASE", "students.db")


def get_db():
    return sqlite3.connect(DATABASE)


def initialize_database():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                usn TEXT UNIQUE NOT NULL,
                department TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    with get_db() as conn:
        if search:
            students = conn.execute("""
                SELECT name, usn, department
                FROM students
                WHERE name LIKE ? OR usn LIKE ? OR department LIKE ?
                ORDER BY id DESC
            """, (f"%{search}%", f"%{search}%", f"%{search}%")).fetchall()
        else:
            students = conn.execute("""
                SELECT name, usn, department
                FROM students
                ORDER BY id DESC
            """).fetchall()

        total = conn.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0]

        departments = conn.execute(
            "SELECT COUNT(DISTINCT department) FROM students"
        ).fetchone()[0]

    return render_template(
        "index.html",
        students=students,
        total=total,
        departments=departments,
        search=search
    )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    usn = request.form.get("usn", "").strip().upper()
    department = request.form.get("department", "").strip()

    if not name or not usn or not department:
        return "All fields are required.", 400

    try:
        with get_db() as conn:
            conn.execute(
                "INSERT INTO students (name, usn, department) VALUES (?, ?, ?)",
                (name, usn, department)
            )
    except sqlite3.IntegrityError:
        return "This USN is already registered.", 409

    return redirect("/")


@app.route("/delete/<usn>", methods=["POST"])
def delete_student(usn):
    with get_db() as conn:
        conn.execute("DELETE FROM students WHERE usn = ?", (usn,))
    return redirect("/")


@app.route("/health")
def health():
    try:
        with get_db() as conn:
            conn.execute("SELECT 1")

        return jsonify({
            "status": "healthy",
            "application": "CampusPulse",
            "version": "1.0.0",
            "database": "connected"
        }), 200

    except sqlite3.Error:
        return jsonify({"status": "unhealthy"}), 503


initialize_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
# Automatic CI CD trigger test

# Automatic CI CD trigger test

# Automatic CI CD trigger test
