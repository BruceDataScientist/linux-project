from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Query, status
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine
from app.database import get_db
from app.schemas import StudentCreate, StudentRead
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
