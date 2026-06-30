"""SQLAlchemy oturum / engine yönetimi."""
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


class Base(DeclarativeBase):
    """Tüm ORM modellerinin temel sınıfı."""


def get_db() -> Generator:
    """FastAPI bağımlılığı: istek başına DB oturumu."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
