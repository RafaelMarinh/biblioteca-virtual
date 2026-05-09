"""
Main FastAPI application for the Library API.
Configures the app, creates database tables, and includes routers.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI

from .database import engine, Base
from .routers import books


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for FastAPI application.
    Creates database tables on startup.
    
    This replaces the deprecated @app.on_event("startup") decorator.
    """
    # Startup: Create all tables
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown: cleanup if needed (none required for this app)


# Create FastAPI application with metadata for Swagger documentation
app = FastAPI(
    title="Library API",
    description="""
    A virtual library management API built with FastAPI.
    
    ## Features
    
    * **Create books** - Register new books with title, author, publication date, and summary
    * **List books** - Retrieve all books with pagination support
    * **Search books** - Find books by title or author (case-insensitive)
    * **Get book details** - Retrieve a specific book by ID
    
    ## Database
    
    Uses SQLite for data persistence with SQLAlchemy ORM.
    
    ## Validation
    
    All endpoints include comprehensive input validation and proper HTTP status codes.
    """,
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include books router
app.include_router(books.router)


@app.get(
    "/",
    tags=["root"],
    summary="Root endpoint",
    description="Welcome message and API information"
)
def root():
    """
    Root endpoint returning API information.
    """
    return {
        "message": "Welcome to the Library API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


# Run with: uvicorn q1_library_api.app.main:app --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
