"""
Unit tests for the Library API endpoints.
Uses in-memory SQLite database and httpx.AsyncClient for testing.
"""
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date

from q1_library_api.app.main import app
from q1_library_api.app.database import Base, get_db
from q1_library_api.app.models import Book


from sqlalchemy.pool import StaticPool

# Use in-memory SQLite with StaticPool to ensure the connection (and tables) 
# persists across async calls and avoids I/O issues in Docker volumes
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """
    Override the get_db dependency to use the test database.
    """
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


# Override the dependency
app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function", autouse=True)
def setup_database():
    """
    Fixture to create and drop tables before/after each test.
    autouse=True means this runs automatically for every test.
    scope="function" ensures it runs for each test function.
    """
    # Drop tables first (clean slate)
    Base.metadata.drop_all(bind=engine)
    # Create tables
    Base.metadata.create_all(bind=engine)
    yield
    # Drop tables after test
    Base.metadata.drop_all(bind=engine)


@pytest.mark.asyncio
async def test_create_book_success():
    """
    Test successful book creation (201 Created).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook of agile software craftsmanship"
            }
        )
    
    assert response.status_code == 201
    data = response.json()
    assert data["titulo"] == "Clean Code"
    assert data["autor"] == "Robert C. Martin"
    assert data["data_publicacao"] == "2008-08-01"
    assert data["resumo"] == "A handbook of agile software craftsmanship"
    assert "id" in data


@pytest.mark.asyncio
async def test_create_book_duplicate():
    """
    Test creating a duplicate book (409 Conflict).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create first book
        await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook of agile software craftsmanship"
            }
        )
        
        # Try to create duplicate
        response = await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "Different summary"
            }
        )
    
    assert response.status_code == 409
    assert "already exists" in response.json()["detail"]


@pytest.mark.asyncio
async def test_create_book_invalid_payload():
    """
    Test creating a book with invalid payload (422 Unprocessable Entity).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Missing required field (titulo)
        response = await client.post(
            "/books",
            json={
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01"
            }
        )
    
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_book_invalid_date():
    """
    Test creating a book with invalid date format (422 Unprocessable Entity).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "invalid-date",
                "resumo": "A handbook"
            }
        )
    
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_list_books():
    """
    Test listing all books with pagination.
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create some books
        await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook"
            }
        )
        await client.post(
            "/books",
            json={
                "titulo": "The Pragmatic Programmer",
                "autor": "Andrew Hunt",
                "data_publicacao": "1999-10-20",
                "resumo": "Your journey to mastery"
            }
        )
        
        # List all books
        response = await client.get("/books")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["titulo"] == "Clean Code"
    assert data[1]["titulo"] == "The Pragmatic Programmer"


@pytest.mark.asyncio
async def test_list_books_pagination():
    """
    Test pagination with skip and limit parameters.
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create 3 books
        for i in range(3):
            await client.post(
                "/books",
                json={
                    "titulo": f"Book {i+1}",
                    "autor": f"Author {i+1}",
                    "data_publicacao": "2020-01-01",
                    "resumo": f"Summary {i+1}"
                }
            )
        
        # Get second page (skip 1, limit 2)
        response = await client.get("/books?skip=1&limit=2")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["titulo"] == "Book 2"


@pytest.mark.asyncio
async def test_search_books_by_titulo():
    """
    Test searching books by title (case-insensitive).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create books
        await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook"
            }
        )
        await client.post(
            "/books",
            json={
                "titulo": "The Pragmatic Programmer",
                "autor": "Andrew Hunt",
                "data_publicacao": "1999-10-20",
                "resumo": "Your journey"
            }
        )
        
        # Search by titulo (case-insensitive)
        response = await client.get("/books/search?titulo=clean")
    
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert len(data["results"]) == 1
    assert data["results"][0]["titulo"] == "Clean Code"


@pytest.mark.asyncio
async def test_search_books_by_autor():
    """
    Test searching books by author (case-insensitive).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create books
        await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook"
            }
        )
        await client.post(
            "/books",
            json={
                "titulo": "The Pragmatic Programmer",
                "autor": "Andrew Hunt",
                "data_publicacao": "1999-10-20",
                "resumo": "Your journey"
            }
        )
        
        # Search by autor (case-insensitive)
        response = await client.get("/books/search?autor=martin")
    
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert len(data["results"]) == 1
    assert data["results"][0]["autor"] == "Robert C. Martin"


@pytest.mark.asyncio
async def test_search_books_no_params():
    """
    Test searching without parameters (400 Bad Request).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/books/search")
    
    assert response.status_code == 400
    assert "required" in response.json()["detail"].lower()


@pytest.mark.asyncio
async def test_search_books_no_results():
    """
    Test searching with no matching results.
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create a book
        await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook"
            }
        )
        
        # Search for non-existent book
        response = await client.get("/books/search?titulo=nonexistent")
    
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 0
    assert len(data["results"]) == 0


@pytest.mark.asyncio
async def test_get_book_by_id():
    """
    Test getting a specific book by ID.
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create a book
        create_response = await client.post(
            "/books",
            json={
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook"
            }
        )
        book_id = create_response.json()["id"]
        
        # Get book by ID
        response = await client.get(f"/books/{book_id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == book_id
    assert data["titulo"] == "Clean Code"


@pytest.mark.asyncio
async def test_get_book_not_found():
    """
    Test getting a non-existent book (404 Not Found).
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/books/999")
    
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()
