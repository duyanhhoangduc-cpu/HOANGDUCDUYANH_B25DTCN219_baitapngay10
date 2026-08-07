from sqlalchemy.orm import Session
from book_model import BookModel
from book_schema import (
    BookCreateSchema,
    BookUpdateSchema,
)


def get_all_books(db: Session):
    return db.query(BookModel).all()


def get_book_by_id(db: Session, book_id: int):
    return (
        db.query(BookModel)
        .filter(BookModel.id == book_id)
        .first()
    )


def create_book(db: Session, book: BookCreateSchema):
    db_book = BookModel(**book.model_dump())

    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    return db_book


def update_book(
    db: Session,
    book_id: int,
    book: BookUpdateSchema
):
    db_book = get_book_by_id(db, book_id)

    if db_book is None:
        return None

    update_data = book.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)

    return db_book


def delete_book(db: Session, book_id: int):
    db_book = get_book_by_id(db, book_id)

    if db_book is None:
        return False

    db.delete(db_book)
    db.commit()

    return True