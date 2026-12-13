import os
from collections.abc import Generator
from pathlib import Path

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker


database_url = os.getenv("DATABASE_URL")
if database_url:
    connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
    engine = create_engine(database_url, pool_pre_ping=True, connect_args=connect_args)
else:
    # Keep a fresh local checkout runnable without requiring a MySQL server.
    default_database = Path(__file__).resolve().parent.parent / "school_student_management.db"
    if os.getenv("MYSQL_HOST") or os.getenv("MYSQL_DATABASE") or os.getenv("MYSQL_USER"):
        database_url = URL.create(
            drivername="mysql+pymysql",
            username=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            host=os.getenv("MYSQL_HOST", "localhost"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            database=os.getenv("MYSQL_DATABASE", "school_student_management"),
            query={"charset": "utf8mb4"},
        )
        engine = create_engine(database_url, pool_pre_ping=True)
    else:
        engine = create_engine(
            f"sqlite:///{default_database.as_posix()}",
            connect_args={"check_same_thread": False},
            pool_pre_ping=True,
        )

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
