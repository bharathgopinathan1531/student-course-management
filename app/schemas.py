from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str
    department: str

class StudentResponse(StudentCreate):
    student_id: int

    class Config:
        from_attributes = True
        
class CourseCreate(BaseModel):
    course_name: str
    credits: int
    
class CourseResponse(CourseCreate):
    course_id: int
    
    class Config:
        from_attributes = True
        
class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int                