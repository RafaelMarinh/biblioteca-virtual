"""
Database configuration for the Library API.
Sets up SQLAlchemy engine, session, and base model.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database URL - creates library.db in the q1_library_api directory
SQLALCHEMY_DATABASE_URL = "sqlite:///./q1_library_api/library.db"

# Create SQLAlchemy engine
# connect_args={"check_same_thread": False} is needed for SQLite
# to allow multiple threads to access the database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create SessionLocal class for database sessions
# Each instance of SessionLocal will be a database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for declarative models
# All ORM models will inherit from this Base
Base = declarative_base()


def get_db():
    """
    Dependency function that yields a database session.
    Ensures the session is closed after the request is completed.
    
    Usage in FastAPI endpoints:
        def endpoint(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
