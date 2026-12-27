
import sqlite3


def connect_db():
    conn = sqlite3.connect("database.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT,
            email TEXT,
            phone TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            attendance_date TEXT,
            status TEXT,
            UNIQUE(student_id, attendance_date)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            subject TEXT,
            total_marks INTEGER,
            obtained_marks INTEGER,
            UNIQUE(student_id, subject)
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, age, course, email, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, age, course, email, phone)
        VALUES (?, ?, ?, ?, ?)
    """, (name, age, course, email, phone))

    conn.commit()
    conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    conn.close()
    return records


def search_student(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    records = cursor.fetchall()
    conn.close()
    return records


def update_student(student_id, name, age, course, email, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name=?, age=?, course=?, email=?, phone=?
        WHERE id=?
    """, (name, age, course, email, phone, student_id))

    conn.commit()
    updated = cursor.rowcount
    conn.close()
    return updated


def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    return deleted


def mark_attendance(student_id, attendance_date, status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO attendance
        (student_id, attendance_date, status)
        VALUES (?, ?, ?)
    """, (student_id, attendance_date, status))

    conn.commit()
    conn.close()


def view_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM attendance
        ORDER BY attendance_date DESC
    """)

    records = cursor.fetchall()
    conn.close()
    return records


def add_marks(student_id, subject, total_marks, obtained_marks):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO marks
        (student_id, subject, total_marks, obtained_marks)
        VALUES (?, ?, ?, ?)
    """, (student_id, subject, total_marks, obtained_marks))

    conn.commit()
    conn.close()


def view_marks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM marks
        ORDER BY student_id
    """)

    records = cursor.fetchall()
    conn.close()
    return records
