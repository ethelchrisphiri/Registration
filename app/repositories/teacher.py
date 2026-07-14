from database import get_connection

def add_teacher(name, department, email, salary, hire_date):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers (name, department, email, salary, hire_date) VALUES (?, ?, ?, ?, ?)',
            (name, department, email, salary, hire_date)
        )

def update_teacher(teacher_id, name, department, email, salary, hire_date):
    with get_connection() as connection:
        connection.execute(
            'UPDATE teachers SET name=?, department=?, email=?, salary=?, hire_date=? WHERE id=?',
            (name, department, email, salary, hire_date, teacher_id)
        )

def get_teacher():
    with get_connection() as connection:
        return connection.execute('SELECT* FROM teachers').fetchall()

def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id=?', (teacher_id,))
def get_teacher(teacher_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers WHERE id=?', (teacher_id,)).fetchone()
