from sqlalchemy.orm import Session
from q1_library_api.app.database import SessionLocal, engine, Base
from q1_library_api.app.models import Book
from datetime import date

def seed_db():
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Check if we already have books
    if db.query(Book).count() > 0:
        print("Database already seeded.")
        db.close()
        return

    print("Seeding database...")
    
    sample_books = [
        Book(
            titulo="Clean Code",
            autor="Robert C. Martin",
            data_publicacao=date(2008, 8, 1),
            resumo="A handbook of agile software craftsmanship."
        ),
        Book(
            titulo="The Pragmatic Programmer",
            autor="Andrew Hunt",
            data_publicacao=date(1999, 10, 20),
            resumo="Your journey to mastery."
        ),
        Book(
            titulo="Python Fluent",
            autor="Luciano Ramalho",
            data_publicacao=date(2015, 8, 20),
            resumo="Clear, concise, and effective programming."
        ),
        Book(
            titulo="FastAPI Web Development",
            autor="Bill Lubanovic",
            data_publicacao=date(2023, 1, 1),
            resumo="Modern Python Web Development."
        )
    ]
    
    db.add_all(sample_books)
    db.commit()
    db.close()
    print("Seeding complete!")

if __name__ == "__main__":
    seed_db()
