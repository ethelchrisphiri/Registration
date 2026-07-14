from pydantic import BaseModel

class Teacher(BaseModel):
    name: str
    department: str
    email: str
    salary: int
    hire_date: str 
