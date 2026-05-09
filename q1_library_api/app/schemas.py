"""
Pydantic schemas for request/response validation in the Library API.
Uses Pydantic v2 syntax with ConfigDict.
"""
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class BookCreate(BaseModel):
    """
    Schema for creating a new book.
    All fields are required except resumo.
    """
    titulo: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Book title",
        examples=["Clean Code"]
    )
    autor: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Book author",
        examples=["Robert C. Martin"]
    )
    data_publicacao: date = Field(
        ...,
        description="Publication date in YYYY-MM-DD format",
        examples=["2008-08-01"]
    )
    resumo: Optional[str] = Field(
        None,
        description="Book summary or description",
        examples=["A handbook of agile software craftsmanship"]
    )
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook of agile software craftsmanship"
            }
        }
    )


class BookRead(BaseModel):
    """
    Schema for reading a book from the database.
    Includes the auto-generated id field.
    """
    id: int = Field(..., description="Book ID")
    titulo: str = Field(..., description="Book title")
    autor: str = Field(..., description="Book author")
    data_publicacao: date = Field(..., description="Publication date")
    resumo: Optional[str] = Field(None, description="Book summary")
    
    model_config = ConfigDict(
        from_attributes=True,  # Pydantic v2: replaces orm_mode=True
        json_schema_extra={
            "example": {
                "id": 1,
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "A handbook of agile software craftsmanship"
            }
        }
    )


class BookSearchResult(BaseModel):
    """
    Schema for search results.
    Contains a list of books matching the search criteria.
    """
    results: list[BookRead] = Field(
        ...,
        description="List of books matching the search criteria"
    )
    count: int = Field(
        ...,
        description="Total number of results found"
    )
    
    model_config = ConfigDict(
        json_schema_extra={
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
    )
