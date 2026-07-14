
from fastapi import APIRouter
from Schemas.teacher import Teacher
from repositories.teacher import(
    get_teacher,
    add_teacher,
    get_teacher,
    update_teacher,
    delete_teacher,
)
router = APIRouter(prefix="/teachers", tags =["teachers"])


@router.get("")
def list_teachers():
    return get_teacher()

@router.post("")
def create_teacher(teacher: Teacher):
    add_teacher(teacher.name, teacher.department, teacher.email, teacher.salary, teacher.hire_date)
    return {"message": f"Teacher {teacher.name} added successfully"}

@router.put("{id}")
def edit_teacher(teacher_id: int, teacher: Teacher):
    update_teacher(teacher_id, teacher.name, teacher.department, teacher.email, teacher.salary, teacher.hire_date)
    return {"message": f"Teacher with ID {teacher_id} updated"}

@router.delete("{id}")
def remove_teacher(teacher_id: int):
    delete_teacher(teacher_id)
    return {"message": f"Teacher with ID {teacher_id} deleted"}
router.get("/{teacher_id}")
def read_teacher(teacher_id: int):
    return get_teacher(teacher_id)