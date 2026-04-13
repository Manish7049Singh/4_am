from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.db.session import get_db
from app.models.student import Student
from app.schemas.student import StudentCreate

router = APIRouter()


# CREATE STUDENT
@router.post("/create")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    try:
        new_student = Student(
            student_id=student.student_id,
            name=student.name,
            email=student.email,
            phone=student.phone,
            department=student.department,
            year=student.year
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return {
            "message": "Student created"
        }

    except IntegrityError:

        db.rollback()

        return {
            "error": "Student with this email or ID already exists"
        }


# GET ALL STUDENTS
@router.get("/all")
def get_all_students(
    db: Session = Depends(get_db)
):

    students = db.query(Student).all()

    return students


# UPDATE STUDENT
@router.put("/update/{student_id}")
def update_student(
    student_id: str,
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    db_student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    if not db_student:
        return {
            "error": "Student not found"
        }

    db_student.name = student.name
    db_student.email = student.email
    db_student.phone = student.phone
    db_student.department = student.department
    db_student.year = student.year

    db.commit()
    db.refresh(db_student)

    return {
        "message": "Student updated"
    }


# DELETE STUDENT
@router.delete("/delete/{student_id}")
def delete_student(
    student_id: str,
    db: Session = Depends(get_db)
):

    db_student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    if not db_student:
        return {
            "error": "Student not found"
        }

    db.delete(db_student)
    db.commit()

    return {
        "message": "Student deleted"
    }