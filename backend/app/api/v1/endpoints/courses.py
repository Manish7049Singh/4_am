from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.db.session import get_db
from app.models.course import Course
from app.schemas.course import CourseCreate

router = APIRouter()


# CREATE COURSE
@router.post("/create")
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db)
):

    try:
        new_course = Course(
            course_code=course.course_code,
            name=course.name,
            department=course.department,
            semester=course.semester,
            credits=course.credits
        )

        db.add(new_course)
        db.commit()
        db.refresh(new_course)

        return {
            "message": "Course created"
        }

    except IntegrityError:

        db.rollback()

        return {
            "error": "Course with this code already exists"
        }


# GET ALL COURSES
@router.get("/all")
def get_all_courses(
    db: Session = Depends(get_db)
):

    courses = db.query(Course).all()

    return courses


# UPDATE COURSE
@router.put("/update/{course_code}")
def update_course(
    course_code: str,
    course: CourseCreate,
    db: Session = Depends(get_db)
):

    db_course = db.query(Course).filter(
        Course.course_code == course_code
    ).first()

    if not db_course:
        return {
            "error": "Course not found"
        }

    db_course.name = course.name
    db_course.department = course.department
    db_course.semester = course.semester
    db_course.credits = course.credits

    db.commit()
    db.refresh(db_course)

    return {
        "message": "Course updated"
    }


# DELETE COURSE
@router.delete("/delete/{course_code}")
def delete_course(
    course_code: str,
    db: Session = Depends(get_db)
):

    db_course = db.query(Course).filter(
        Course.course_code == course_code
    ).first()

    if not db_course:
        return {
            "error": "Course not found"
        }

    db.delete(db_course)
    db.commit()

    return {
        "message": "Course deleted"
    }