from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate

router = APIRouter()


# MARK ATTENDANCE
@router.post("/mark")
def mark_attendance(
    attendance: AttendanceCreate,
    db: Session = Depends(get_db)
):

    new_attendance = Attendance(
        student_id=attendance.student_id,
        course_id=attendance.course_id,
        date=attendance.date,
        status=attendance.status
    )

    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)

    return {
        "message": "Attendance recorded"
    }


# GET ATTENDANCE
@router.get("/all")
def get_all_attendance(
    db: Session = Depends(get_db)
):

    records = db.query(Attendance).all()

    return records