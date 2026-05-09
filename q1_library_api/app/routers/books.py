"""
Books router with all CRUD endpoints for the Library API.
Implements RESTful best practices with proper status codes and error handling.
"""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional

from ..database import get_db
from ..models import Book
from ..schemas import BookCreate, BookRead, BookSearchResult

# Create router with prefix and tags for Swagger organization
router = APIRouter(
    prefix="/books",
    tags=["books"]
)


@router.post(
    "",
    response_model=BookRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new book",
    description="Register a new book in the library. Returns 409 if a book with the same title and author already exists.",
    responses={
        201: {
            "description": "Book created successfully",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "titulo": "Clean Code",
                        "autor": "Robert C. Martin",
                        "data_publicacao": "2008-08-01",
                        "resumo": "A handbook of agile software craftsmanship"
                    }
                }
            }
        },
        409: {
            "description": "Book with same title and author already exists",
            "content": {
                "application/json": {
                    "example": {"detail": "Book with this title and author already exists"}
                }
            }
        },
        422: {
            "description": "Validation error - invalid input data"
        }
    }
)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    """
    Create a new book in the library.
    
    Args:
        book: Book data (titulo, autor, data_publicacao, resumo)
        db: Database session
    
    Returns:
        BookRead: The created book with its ID
    
    Raises:
        HTTPException 409: If book with same title and author exists
    """
    # Check for duplicate (same title + author)
    existing_book = db.query(Book).filter(
        Book.titulo == book.titulo,
        Book.autor == book.autor
    ).first()
    
    if existing_book:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Book with this title and author already exists"
        )
    
    # Create new book instance
    db_book = Book(
        titulo=book.titulo,
        autor=book.autor,
        data_publicacao=book.data_publicacao,
        resumo=book.resumo
    )
    
    # Add to database and commit
    db.add(db_book)
    db.commit()
    db.refresh(db_book)  # Refresh to get the auto-generated ID
    
    return db_book


@router.get(
    "",
    response_model=list[BookRead],
    summary="List all books",
    description="Retrieve all books with pagination support using skip and limit parameters.",
    responses={
        200: {
            "description": "List of books retrieved successfully",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": 1,
                            "titulo": "Clean Code",
                            "autor": "Robert C. Martin",
                            "data_publicacao": "2008-08-01",
                            "resumo": "A handbook of agile software craftsmanship"
                        },
                        {
                            "id": 2,
                            "titulo": "The Pragmatic Programmer",
                            "autor": "Andrew Hunt",
                            "data_publicacao": "1999-10-20",
                            "resumo": "Your journey to mastery"
                        }
                    ]
                }
            }
        }
    }
)
def list_books(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    db: Session = Depends(get_db)
):
    """
    List all books with pagination.
    
    Args:
        skip: Number of records to skip (default: 0)
        limit: Maximum number of records to return (default: 100, max: 1000)
        db: Database session
    
    Returns:
        list[BookRead]: List of books
    """
    books = db.query(Book).offset(skip).limit(limit).all()
    return books


@router.get(
    "/search",
    response_model=BookSearchResult,
    summary="Search books by title or author",
    description="Search for books by title or author (case-insensitive). At least one search parameter is required.",
    responses={
        200: {
            "description": "Search results retrieved successfully",
            "content": {
                "application/json": {
                    "example": {
                        "results": [
                            {
                                "id": 1,
                                "titulo": "Clean Code",
                                "autor": "Robert C. Martin",
                                "data_publicacao": "2008-08-01",
                                "resumo": "A handbook of agile software craftsmanship"
                            }
                        ],
                        "count": 1
                    }
                }
            }
        },
        400: {
            "description": "No search parameters provided",
            "content": {
                "application/json": {
                    "example": {"detail": "At least one search parameter (titulo or autor) is required"}
                }
            }
        }
    }
)
def search_books(
    titulo: Optional[str] = Query(None, description="Search by book title (case-insensitive)"),
    autor: Optional[str] = Query(None, description="Search by author name (case-insensitive)"),
    db: Session = Depends(get_db)
):
    """
    Search books by title or author using case-insensitive LIKE query.
    
    Args:
        titulo: Optional title search term
        autor: Optional author search term
        db: Database session
    
    Returns:
        BookSearchResult: Search results with count
    
    Raises:
        HTTPException 400: If no search parameters provided
    """
    # Validate that at least one search parameter is provided
    if not titulo and not autor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one search parameter (titulo or autor) is required"
        )
    
    # Build query with OR condition for titulo and/or autor
    query = db.query(Book)
    
    filters = []
    if titulo:
        # Case-insensitive LIKE search for titulo
        filters.append(Book.titulo.ilike(f"%{titulo}%"))
    if autor:
        # Case-insensitive LIKE search for autor
        filters.append(Book.autor.ilike(f"%{autor}%"))
    
    # Apply OR filter if multiple search terms
    if filters:
        query = query.filter(or_(*filters))
    
    # Execute query
    results = query.all()
    
    return BookSearchResult(
        results=results,
        count=len(results)
    )


@router.get(
    "/{book_id}",
    response_model=BookRead,
    summary="Get book by ID",
    description="Retrieve a specific book by its ID. Returns 404 if the book is not found.",
    responses={
        200: {
            "description": "Book retrieved successfully",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "titulo": "Clean Code",
                        "autor": "Robert C. Martin",
                        "data_publicacao": "2008-08-01",
                        "resumo": "A handbook of agile software craftsmanship"
                    }
                }
            }
        },
        404: {
            "description": "Book not found",
            "content": {
                "application/json": {
                    "example": {"detail": "Book not found"}
                }
            }
        }
    }
)
def get_book(book_id: int, db: Session = Depends(get_db)):
    """
    Get a specific book by ID.
    
    Args:
        book_id: The ID of the book to retrieve
        db: Database session
    
    Returns:
        BookRead: The requested book
    
    Raises:
        HTTPException 404: If book not found
    """
    book = db.query(Book).filter(Book.id == book_id).first()
    
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    
    return book
