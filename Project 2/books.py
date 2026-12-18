from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class Book:
	id: int
	title: str
	author: str
	description: str
	rating: int

	def __init__(self, id, title, author, description, rating):
		self.id = id
		self.title = title
		self.author = author
		self.description = description
		self.rating = rating


class BookRequest(BaseModel):
	# id: Optional[int] = None
	id: Optional[int] = Field(description="ID is not needed on create", default=None)
	title: str = Field(min_length=3)
	author: str = Field(min_length=1)
	description: str = Field(min_length=10, max_length=100)
	rating: int = Field(gt=0, lt=6)

	model_config = {
		"json_schema_extra": {
			"example": {
				"title": "A new book",
				"author": "sanjaypython",
				"description": "A new description.",
				"rating": 3
			}
		}
	}




BOOKS = [
	Book(1, "Computer Science Pro", "codingwithsanjay", "A very good book.", 5),
	Book(2, "Be Fast with FastAPI", "codingwithsanjay", "A great book!", 4),
	Book(3, "Master Endpoints", "codingwithsanjay", "A awesome book!", 5),
	Book(4, "HP1", "Author 1", "A very good book.", 3),
	Book(5, "HP2", "Author 2", "A very good book.", 2),
	Book(6, "HP3", "Author 3", "A very good book.", 1),
]

# Read all books
@app.get("/books")
async def read_books():
	return BOOKS


# Create book
@app.post("/books/create-book")
async def create_book(book_request: BookRequest):
	# new_book = Book(**book_request.dict())	# ** expand to key-value pairs, .dict() convert to dictionary format

	new_book = Book(**book_request.model_dump())
	# print(type(new_book))
	BOOKS.append(find_book_id(new_book))


def find_book_id(book: Book):
	# if len(BOOKS) > 0:
	# 	book.id = BOOKS[-1].id + 1
	# else:
	# 	book.id = 1

	# OR

	book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1

	return book