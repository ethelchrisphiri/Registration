from pydantic import BaseModel

class Course(BaseModel):
    title: str
    code: str       
    credits: int
    duration_weeks: int
    description: str
