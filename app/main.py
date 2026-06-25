from fastapi import FastAPI
from pydantic import BaseModel
from database import create_table, add_student, get_student,get_courses,get_teacher,add_teacher,add_course
app = FastAPI()
@app.get("/")
def home():
    return "Message: Welcome to my first server"    
@app.get("/students")
def list_students():
    students = get_students()
    return students
    
@app.get("/teachers")
def list_teachers():
    return database.get_teachers()
@app.get("/courses")
def list_courses():
    return database.get_courses()

class Student(BaseModel):
    name:str
    age:int
    email:str
    country:str
    id_number:int

class Teacher(BaseModel):
    name: str
    department: str
    email: str
    salary: int
    hire_date: str 

class Course(BaseModel):
    title: str
    code: str       
    credits: int
    duration_weeks: int
    description: str

students=[]
@app.post("/students")
def register_students(student:Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)
@app.post("/teachers")
def create_teacher(teacher: Teacher):
    database.add_teacher(teacher.name, teacher.department, teacher.email, teacher.salary, teacher.hire_date)
    return {"message": f"Teacher {teacher.name} added successfully"}
@app.post("/courses")
def create_course(course: Course):
    database.add_course(course.title, course.code, course.credits, course.duration_weeks, course.description)
    return {"message": f"Course {course.title} added successfully"}


@app.put("/teachers/{teacher_id}")
def edit_teacher(teacher_id: int, teacher: Teacher):
    database.update_teacher(teacher_id, teacher.name, teacher.department, teacher.email, teacher.salary, teacher.hire_date)
    return {"message": f"Teacher with ID {teacher_id} updated"}
@app.put("/courses/{course_id}")
def edit_course(course_id: int, course: Course):
    database.update_course(course_id, course.title, course.code, course.credits, course.duration_weeks, course.description)
    return {"message": f"Course with ID {course_id} updated"}
@app.delete("/teachers/{teacher_id}")
def remove_teacher(teacher_id: int):
    database.delete_teacher(teacher_id)
    return {"message": f"Teacher with ID {teacher_id} deleted"}
@app.delete("/courses/{course_id}")
def remove_course(course_id: int):
    database.delete_course(course_id)
    return {"message": f"Course with ID {course_id} deleted"}

   
    