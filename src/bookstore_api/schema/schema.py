from pydantic import BaseModel
from typing import List

class AuthorBase(BaseModel):
    author: str
    description: str

class BookBase(BaseModel):
    name: str
    price: int
    page: int

class CreateAuthor(AuthorBase):
    pass

class CreateBook(BookBase):
    author_id: int

class GetOneAuthor(AuthorBase):
    id: int
    
    class Config:
        from_attributes = True

class GetOneBook(BookBase):
    id: int
    rented: bool
    author_rel: GetOneAuthor

    class Config:
        from_attributes = True

class AuthorDetail(GetOneAuthor):
    books: List[BookBase]