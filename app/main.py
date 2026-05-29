from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal,engine
from app.models import Base,Student,Course,Enrollment
from app.schemas import StudentCreate,StudentResponse,CourseCreate,CourseResponse,EnrollmentCreate


app = FastAPI()

Base.metadata.create_all(bind=engine)

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Home API
@app.get("/")
def home():
    return {"message": "Student Course Management System"}

# Create Student
@app.post("/students", response_model=StudentResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    db_student = Student(
        name=student.name,
        email=student.email,
        department=student.department
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student

# Get All Students
@app.get("/students")
def get_students(
    db: Session = Depends(get_db)
):
    students = db.query(Student).all()
    return students

# Get Student By ID
@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

# Update Student
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    db_student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    if not db_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db_student.name = student.name
    db_student.email = student.email
    db_student.department = student.department

    db.commit()
    db.refresh(db_student)

    return db_student

# Delete Student
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    db_student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    if not db_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
# create course
@app.post("/courses", response_model=CourseResponse)
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db)
):
    db_course = Course(
        course_name=course.course_name,
        credits=course.credits
    )

    db.add(db_course)
    db.commit()
    db.refresh(db_course)

    return db_course
    db.delete(db_student)
    db.commit()

    return {"message": "Student deleted successfully"}

#Get all courses
@app.get("/courses")
def get_courses(
    db: Session = Depends(get_db)
):
    courses = db.query(Course).all()
    return courses

#Get courses by ID
@app.get("/courses/{course_id}")
def get_course(
    course_id: int,
    db: Session = Depends(get_db)
):
    course = db.query(Course).filter(
        Course.course_id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return course

#Update course
@app.put("/courses/{course_id}")
def update_course(
    course_id: int,
    course: CourseCreate,
    db: Session = Depends(get_db)
):
    db_course = db.query(Course).filter(
        Course.course_id == course_id
    ).first()

    if not db_course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    db_course.course_name = course.course_name
    db_course.credits = course.credits

    db.commit()
    db.refresh(db_course)

    return db_course

#Delete course
@app.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db)
):
    db_course = db.query(Course).filter(
        Course.course_id == course_id
    ).first()

    if not db_course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    db.delete(db_course)
    db.commit()

    return {"message": "Course deleted successfully"}

@app.post("/enroll")
def enroll_student(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.student_id == enrollment.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    course = db.query(Course).filter(
        Course.course_id == enrollment.course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    existing = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment.student_id,
        Enrollment.course_id == enrollment.course_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Student already enrolled"
        )

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return {
        "message": "Student enrolled successfully"
    }
    
    @app.get("/enrollments")
    def get_enrollments(
    db: Session = Depends(get_db)
):
     enrollments = db.query(Enrollment).all()
    return enrollments

@app.get("/enrollments")
def get_enrollments(
    db: Session = Depends(get_db)
):
    enrollments = db.query(Enrollment).all()
    return enrollments
@app.delete("/enrollments/{enrollment_id}")
def delete_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):
    enrollment = db.query(Enrollment).filter(
        Enrollment.enrollment_id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment not found"
        )

    db.delete(enrollment)
    db.commit()

    return {"message": "Enrollment deleted successfully"}


