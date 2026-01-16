from fastapi import APIRouter, Depends
from starlette import status
from bookstore_api.database import get_db
from bookstore_api.schema.schema import CreateAuthor, GetOneAuthor
from sqlalchemy.orm import Session
from typing import List

# CRUD
from bookstore_api.crud.author_crud import author_create

router = APIRouter(
    prefix='/author'
)

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_author(create_author: CreateAuthor, db: Session = Depends(get_db)):
    new_author = author_create(create_author=create_author,
                              db=db)
    return {
        'message':'새로운 작가가 저장되었습니다.',
        'data':new_author
    }

@router.get('/', response_model=List[GetOneAuthor])
def get_books(db: Session = Depends(get_db))->List[GetOneAuthor]:
    pass

@router.get('/{author_id}', response_model=GetOneAuthor)
def get_book(author_id: int, db: Session = Depends(get_db)):
    pass