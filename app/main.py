from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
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
