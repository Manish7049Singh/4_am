from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.db.session import get_db
from app.models.faculty import Faculty
from app.schemas.faculty import FacultyCreate

router = APIRouter()


# CREATE FACULTY
@router.post("/create")
def create_faculty(
    faculty: FacultyCreate,
    db: Session = Depends(get_db)
):

    try:
        new_faculty = Faculty(
            faculty_id=faculty.faculty_id,
            name=faculty.name,
            email=faculty.email,
            phone=faculty.phone,
            department=faculty.department,
            designation=faculty.designation
        )

        db.add(new_faculty)
        db.commit()
        db.refresh(new_faculty)

        return {
            "message": "Faculty created"
        }

    except IntegrityError:

        db.rollback()

        return {
            "error": "Faculty with this email or ID already exists"
        }


# GET ALL FACULTY
@router.get("/all")
def get_all_faculty(
    db: Session = Depends(get_db)
):

    faculty = db.query(Faculty).all()

    return faculty


# UPDATE FACULTY
@router.put("/update/{faculty_id}")
def update_faculty(
    faculty_id: str,
    faculty: FacultyCreate,
    db: Session = Depends(get_db)
):

    db_faculty = db.query(Faculty).filter(
        Faculty.faculty_id == faculty_id
    ).first()

    if not db_faculty:
        return {
            "error": "Faculty not found"
        }

    db_faculty.name = faculty.name
    db_faculty.email = faculty.email
    db_faculty.phone = faculty.phone
    db_faculty.department = faculty.department
    db_faculty.designation = faculty.designation

    db.commit()
    db.refresh(db_faculty)

    return {
        "message": "Faculty updated"
    }


# DELETE FACULTY
@router.delete("/delete/{faculty_id}")
def delete_faculty(
    faculty_id: str,
    db: Session = Depends(get_db)
):

    db_faculty = db.query(Faculty).filter(
        Faculty.faculty_id == faculty_id
    ).first()

    if not db_faculty:
        return {
            "error": "Faculty not found"
        }

    db.delete(db_faculty)
    db.commit()

    return {
        "message": "Faculty deleted"
    }