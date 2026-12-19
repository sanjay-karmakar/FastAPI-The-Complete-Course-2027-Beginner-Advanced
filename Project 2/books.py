# CRUD Operation using HTTP Request Methods -> get, post, put, and delete
# 1. New Book class/object
# 2. New BookRequest with Pydantic validation
# 3. Validation for Query and Path parameters
# 4. Raise HTTPException
# 5. Explicitly added status code return

from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status

app = FastAPI()


# 1. New Book class/object
class Book:
	id: int
	title: str
	author: str
	description: str
	rating: int
	published_date: int

	def __init__(self, id, title, author, description, rating, published_date):
		self.id = id
		self.title = title
		self.author = author
		self.description = description
		self.rating = rating
		self.published_date = published_date


# 2. New BookRequest with Pydantic validation
class BookRequest(BaseModel):
	# id: Optional[int] = None
	id: Optional[int] = Field(description="ID is not needed on create", default=None)
	title: str = Field(min_length=3)
	author: str = Field(min_length=1)
	description: str = Field(min_length=10, max_length=100)
	rating: int = Field(gt=0, lt=6)
	published_date: int = Field(gt=1999, lt=2031)

	model_config = {
		"json_schema_extra": {
			"example": {
				"title": "A new book",
				"author": "sanjaypython",
				"description": "A new description.",
				"rating": 3,
				"published_date": 2012,
			}
		}
	}


BOOKS = [
	Book(1, "Computer Science Pro", "codingwithsanjay", "A very good book.", 5, 2010),
	Book(2, "Be Fast with FastAPI", "codingwithsanjay", "A great book!", 4, 2012),
	Book(3, "Master Endpoints", "codingwithsanjay", "A awesome book!", 5, 2013),
	Book(4, "HP1", "Author 1", "A very good book.", 3, 2012),
	Book(5, "HP2", "Author 2", "A very good book.", 2, 2020),
	Book(6, "HP3", "Author 3", "A very good book.", 1, 2011),
]


# Read all books
@app.get("/books", status_code=status.HTTP_200_OK)		# 5. Explicitly added status code return
async def read_books():
	return BOOKS


# Create book
@app.post("/books/create-book", status_code=status.HTTP_201_CREATED)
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


# 3. Validation for Path parameters
@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)	# 5. Explicitly added status code return
async def read_book(book_id: int = Path(gt=0)):	# 3. Validation for Path parameters
	for book in BOOKS:
		if book.id == book_id:
			return book

	raise HTTPException(status_code=404, detail="Book not found")	# 4. Raise HTTPException


# 3. Validation for Query parameters
@app.get("/books/", status_code=status.HTTP_200_OK)
async def read_books_by_rating(book_rating: int = Query(gt=0, lt=6)):	# 3. Validation for Query parameters
	books_to_return = []
	for book in BOOKS:
		if book.rating == book_rating:
			books_to_return.append(book)
	return books_to_return


@app.get("/books/publish/", status_code=status.HTTP_200_OK)	# 5. Explicitly added status code return
async def read_books_by_publish_date(publish_date: int):
	books_to_return = []
	for book in BOOKS:
		if book.published_date == publish_date:
			books_to_return.append(book)
	return books_to_return


@app.put("/books/update-book", status_code=status.HTTP_204_NO_CONTENT)	# 5. Explicitly added status code return
async def update_book(update_book_request: BookRequest):
	book_changed = False
	for i in range(len(BOOKS)):
		if BOOKS[i].id == update_book_request.id:
			BOOKS[i] = update_book_request
			book_changed = True

	if not book_changed:
		raise HTTPException(status_code=404, detail="Book not found")	# 4. Raise HTTPException


# 3. Validation for Query and Path parameters
@app.delete("/books/delete-book/{book_id}", status_code=status.HTTP_204_NO_CONTENT)	# 5. Explicitly added status code return
def delete_book(book_id: int = Path(gt=0)):	# 3. Validation for Path parameters
	# print(book_id)
	book_deleted = False
	for i in range(len(BOOKS)):
		if BOOKS[i].id == book_id:
			BOOKS.pop(i)
			book_deleted = True
			break

	if not book_deleted:
		raise HTTPException(status_code=404, detail="Book not found")	# 4. Raise HTTPException



# 1. New Book class/object
# 2. New BookRequest with Pydantic validation
# 3. Validation for Query and Path parameters
# 4. Raise HTTPException
# 5. Explicitly added status code return