from fastapi import FastAPI

from database import Base, engine
from book_model import BookModel
from book_router import book_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")

app.include_router(book_router.router)