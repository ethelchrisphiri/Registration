from fastapi import APIRouter
from Schemas.student import Student
from repositories.student import(
    add_student,
    get_student,
    get_student,
    update_student,
    delete_student,
)

router = APIRouter(prefix="/students", tags =["students"])

@router.get("")
def list_students():
    return get_student()

@router.post("")
def register_students(student: Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)
@router.get("{id}")
def read_student(student_id: int):
    return get_student(student_id)

@router.put("{id}")
def edit_student(student_id: int, student: Student):
    update_student(student_id, student.name, student.age, student.email, student.country, student.id_number)
    return {"message": f"Student with ID {student_id} updated"}

@router.delete("{id}")
def remove_student(student_id: int):
    delete_student(student_id)
    return {"message": f"Student with ID {student_id} deleted"}
