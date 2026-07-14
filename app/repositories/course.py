from database import get_connection

def add_course(title, code, credits, duration_weeks, description):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO courses (title, code, credits, duration_weeks, description) VALUES (?, ?, ?, ?, ?)',
            (title, code, credits, duration_weeks, description)
        )

def update_course(course_id, title, code, credits, duration_weeks, description):
    with get_connection() as connection:
        connection.execute(
            'UPDATE courses SET title=?, code=?, credits=?, duration_weeks=?, description=? WHERE id=?',
            (title, code, credits, duration_weeks, description, course_id)
        )

def get_courses():
    with get_connection() as connection:
        return connection.execute('SELECT* FROM courses').fetchall()

def delete_course(course_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id=?', (course_id,))
def get_course(course_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses WHERE id=?', (course_id,)).fetchone()
