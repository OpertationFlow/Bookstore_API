from sqlalchemy.orm import Session
from bookstore_api.schema.schema import CreateAuthor


#MySQL
from bookstore_api.models import Authors

def author_create(create_author: CreateAuthor, db: Session):
    new_author = Authors(
        author=create_author.author,
        description=create_author.description
    )
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    return new_author