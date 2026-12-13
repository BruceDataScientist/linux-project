"""Database operations for student records."""

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models import Student
from app.schemas import StudentCreate, StudentUpdate


def create_student(db: Session, student: StudentCreate) -> Student:
    db_student = Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_students(db: Session, skip: int = 0, limit: int = 100) -> list[Student]:
    statement = select(Student).offset(skip).limit(limit).order_by(Student.id)
    return list(db.scalars(statement).all())


def get_student(db: Session, student_id: int) -> Student | None:
    return db.get(Student, student_id)


def search_students(db: Session, query: str) -> list[Student]:
    search_conditions = [Student.student_name.ilike(f"%{query}%")]
    if query.isdecimal():
        search_conditions.append(Student.id == int(query))

    statement = (
        select(Student)
        .where(or_(*search_conditions))
        .order_by(Student.id)
    )
    return list(db.scalars(statement).all())


def update_student(
    db: Session, db_student: Student, student: StudentUpdate
) -> Student:
    for field, value in student.model_dump().items():
        setattr(db_student, field, value)
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, db_student: Student) -> None:
    db.delete(db_student)
    db.commit()
