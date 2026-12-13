"""Database operations for student records."""

from sqlalchemy.orm import Session

from app.models import Student
from app.schemas import StudentCreate


def create_student(db: Session, student: StudentCreate) -> Student:
    db_student = Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student
