from fastapi import APIRouter, Depends
from starlette import status
from bookstore_api.database import get_db
from bookstore_api.schema.schema import GetOneBook, CreateBook
from sqlalchemy.orm import Session
from typing import List

# crud
from bookstore_api.crud.book_crud import book_create, books_get

router = APIRouter(
    prefix='/book'
)

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_book(create_book: CreateBook, db: Session = Depends(get_db)):
    new_book = book_create(create_book=create_book,
                           db=db)
    return {
        "message":"새로운 책이 추가되었습니다.",
        'data':new_book
    }

@router.get('/', response_model=List[GetOneBook], status_code=status.HTTP_202_ACCEPTED)
def get_books(db: Session = Depends(get_db))->List[GetOneBook]:
    new_books = books_get(db=db)
    return new_books

@router.get('/{book_id}', response_model=GetOneBook, status_code=status.HTTP_202_ACCEPTED)
def get_book(book_id: int, db: Session = Depends(get_db))->GetOneBook:
    pass