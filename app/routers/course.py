from fastapi import APIRouter
from Schemas.course import Course
from repositories.course import(
add_course,
get_courses,
update_course,
delete_course,
get_course,
)


router = APIRouter(prefix="/course", tags =["courses"])

@router.get("")
def list_courses():
    return get_courses()

@router.post("")
def create_course(course: Course):
    add_course(course.title, course.code, course.credits, course.duration_weeks, course.description)
    return {"message": f"Course {course.title} added successfully"}

@router.put("{id}")
def edit_course(course_id: int, course: Course):
    update_course(course_id, course.title, course.code, course.credits, course.duration_weeks, course.description)
    return {"message": f"Course with ID {course_id} updated"}
@router.get("{id}")
def read_course(course_id: int):
    return get_course(course_id)

@router.delete("{id}")
def remove_course(course_id: int):
    delete_course(course_id)
    return {"message": f"Course with ID {course_id} deleted"}



