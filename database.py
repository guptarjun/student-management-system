
import sqlite3

DB_NAME = "students.db"


# Connect to database
def connect_db():
    return sqlite3.connect(DB_NAME)


# Create student table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL,
            age INTEGER NOT NULL,
            phone TEXT
        )
    """)

    conn.commit()
    conn.close()


# CREATE operation
def add_student(name, email, course, age, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, email, course, age, phone)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, course, age, phone))

    conn.commit()
    conn.close()


# READ operation
def get_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    conn.close()
    return data


# UPDATE operation
def update_student(student_id, name, email, course, age, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name=?, email=?, course=?, age=?, phone=?
        WHERE id=?
    """, (name, email, course, age, phone, student_id))

    conn.commit()
    conn.close()


# DELETE operation
def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()
