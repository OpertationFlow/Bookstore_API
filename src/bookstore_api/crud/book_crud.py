from sqlalchemy.orm import Session
from bookstore_api.schema.schema import GetOneBook, CreateBook

# MySQL
from bookstore_api.models import Books

# Pydantic
from typing import List


def book_create(create_book: CreateBook, db: Session):
    new_book = Books(
        name=create_book.name,
        price=create_book.price,
        page=create_book.page,
        author_id=create_book.author_id
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def books_get(db: Session)->List[GetOneBook]:
    books = db.query(Books).all()
    return books