from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine
from app.database import get_db
from app.schemas import StudentCreate, StudentRead, StudentUpdate
from app import models  # noqa: F401 - registers Student with SQLAlchemy metadata


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="School Student Management API",
    description="Create, view, search, update, and delete student records.",
    version="1.0.0",
    lifespan=lifespan,
)

DatabaseSession = Annotated[Session, Depends(get_db)]


@app.post(
    "/students/",
    response_model=StudentRead,
    status_code=status.HTTP_201_CREATED,
    tags=["students"],
)
def create_student(student: StudentCreate, db: DatabaseSession) -> StudentRead:
    return crud.create_student(db, student)


@app.get("/students/", response_model=list[StudentRead], tags=["students"])
def read_students(
    db: DatabaseSession,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> list[StudentRead]:
    return crud.get_students(db, skip=skip, limit=limit)


@app.get(
    "/students/search/",
    response_model=list[StudentRead],
    tags=["students"],
)
def search_students(
    query: Annotated[str, Query(min_length=1, max_length=100)],
    db: DatabaseSession,
) -> list[StudentRead]:
    query = query.strip()
    if not query:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Search query must not be blank",
        )
    return crud.search_students(db, query)


@app.get(
    "/students/{student_id}",
    response_model=StudentRead,
    tags=["students"],
)
def read_student(student_id: int, db: DatabaseSession) -> StudentRead:
    student = crud.get_student(db, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )
    return student


@app.put(
    "/students/{student_id}",
    response_model=StudentRead,
    tags=["students"],
)
def replace_student(
    student_id: int,
    student: StudentUpdate,
    db: DatabaseSession,
) -> StudentRead:
    db_student = crud.get_student(db, student_id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )
    return crud.update_student(db, db_student, student)


@app.delete(
    "/students/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["students"],
)
def remove_student(student_id: int, db: DatabaseSession) -> Response:
    student = crud.get_student(db, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )
    crud.delete_student(db, student)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
