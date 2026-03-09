import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from urllib.parse import quote_plus


user = os.getenv("DB_USER")
raw_password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST", "127.0.0.1")
database = "interactions"


if not all([user, raw_password]):
    raise RuntimeError("Database environment variables not set")


password = quote_plus(raw_password)

DATABASE_URL = f"mysql+pymysql://{user}:{password}@{host}:3306/{database}"


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=1800,
    echo=False
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()