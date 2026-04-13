from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.marks import Marks
from app.schemas.marks import MarksCreate

router = APIRouter()


# ADD MARKS
@router.post("/add")
def add_marks(
    marks: MarksCreate,
    db: Session = Depends(get_db)
):

    new_marks = Marks(
        student_id=marks.student_id,
        course_id=marks.course_id,
        exam_type=marks.exam_type,
        marks_obtained=marks.marks_obtained
    )

    db.add(new_marks)
    db.commit()
    db.refresh(new_marks)

    return {
        "message": "Marks recorded successfully"
    }


# GET ALL MARKS
@router.get("/all")
def get_all_marks(
    db: Session = Depends(get_db)
):

    records = db.query(Marks).all()

    return records