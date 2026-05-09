"""
SQLAlchemy ORM models for the Library API.
Defines the Book model with all required fields and indexes.
"""
from sqlalchemy import Column, Integer, String, Date, Text, Index
from .database import Base


class Book(Base):
    """
    Book model representing a book in the virtual library.
    
    Fields:
        id: Primary key, auto-incremented
        titulo: Book title (required, max 200 chars)
        autor: Book author (required, max 100 chars)
        data_publicacao: Publication date (required)
        resumo: Book summary/description (optional, text field)
    
    Indexes:
        - titulo: For efficient title searches
        - autor: For efficient author searches
        - titulo + autor: For duplicate detection
    """
    __tablename__ = "books"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # Book information
    titulo = Column(String(200), nullable=False)
    autor = Column(String(100), nullable=False)
    data_publicacao = Column(Date, nullable=False)
    resumo = Column(Text, nullable=True)
    
    # Create indexes for search optimization
    __table_args__ = (
        Index('idx_titulo', 'titulo'),
        Index('idx_autor', 'autor'),
        Index('idx_titulo_autor', 'titulo', 'autor'),  # For duplicate detection
    )
    
    def __repr__(self):
        return f"<Book(id={self.id}, titulo='{self.titulo}', autor='{self.autor}')>"
