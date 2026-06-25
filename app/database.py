import sqlite3
from contextlib import contextmanager

sqlite_file_name="school.db"

@contextmanager
def get_db_connection():
    connection =sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()

def create_table():
    with get_db_connection() as connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        email TEXT NOT NULL,
        country TEXT NOT NULL,
        id_number INTEGER NOT NULL )''')

        connection.execute('''CREATE TABLE IF NOT EXISTS teachers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            salary INTEGER NOT NULL,
            hire_date TEXT NOT NULL
        )''')

        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            code TEXT NOT NULL UNIQUE,
            credits INTEGER NOT NULL,
            duration_weeks INTEGER NOT NULL,
            description TEXT
        )''') 
def add_student(name,age,email,country,id_number):
    with get_db_connection()  as connection:
        connection.execute(
        'INSERT INTO students(name,age,email,country,id_number)VALUES(?,?,?,?,?)',
       (name,age,email,country,id_number),
       )
def add_teacher(name, department, email, salary, hire_date):
    with get_db_connection() as connection:
        connection.execute(
            'INSERT INTO teachers (name, department, email, salary, hire_date) VALUES (?, ?, ?, ?, ?)',
            (name, department, email, salary, hire_date)
        )
def add_course(title, code, credits, duration_weeks, description):
    with get_db_connection() as connection:
        connection.execute(
            'INSERT INTO courses (title, code, credits, duration_weeks, description) VALUES (?, ?, ?, ?, ?)',
            (title, code, credits, duration_weeks, description)
        )

def update_teacher(teacher_id, name, department, email, salary, hire_date):
    with get_db_connection() as connection:
        connection.execute(
            'UPDATE teachers SET name=?, department=?, email=?, salary=?, hire_date=? WHERE id=?',
            (name, department, email, salary, hire_date, teacher_id)
            
        )
def update_course(course_id, title, code, credits, duration_weeks, description):
    with get_db_connection() as connection:
        connection.execute(
            'UPDATE courses SET title=?, code=?, credits=?, duration_weeks=?, description=? WHERE id=?',
            (title, code, credits, duration_weeks, description, course_id)
        )


def get_student():
    with get_db_connection() as connection:
          return connection.execute('SELECT* FROM students').fetchall()
def get_teacher():
    with get_db_connection as connection:
        return connection.execute('SELECT* FROM teachers').fetchall()
def get_courses():
    with get_db_connection() as connection:
        return connection.execute('SELECT* FROM courses').fetchall()

def delete_course(course_id):
    with get_db_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id=?', (course_id,))
def delete_teacher(teacher_id):
    with get_db_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id=?', (teacher_id,))
