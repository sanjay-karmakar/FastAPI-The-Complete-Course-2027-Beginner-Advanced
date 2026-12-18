from fastapi import FastAPI, Body

app = FastAPI()

# First API endpoint
@app.get("/")
async def first_api():
	return {
		"status": "success",
		"message": "Hello World!"
	}


BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
]
@app.get("/books")
async def read_all_books():
	return BOOKS


# GET Method - Static path param (Python reads - Chronological order TOP to BOTTOM)
@app.get("/books/mybook")
async def read_all_books():
	return {"book_title": "My favorite book!"}


# GET Method - Dynamic param (PATH Parameter)
# @app.get("/books/{dynamic_param}")
# async def read_all_books(dynamic_param):
# 	return {"dynamic_param": dynamic_param}


# GET Method - Get a particular book (PATH Parameter)
@app.get("/books/{book_title}")
async def read_book(book_title: str):
	for book in BOOKS:
		if book.get("title").casefold() == book_title.casefold():
			return book


# GET Method - Get a particular book (QUERY Parameter - "category")
@app.get("/books/")
async def read_book_by_category(category: str):
	books_to_return = []
	for book in BOOKS:
		if book.get("category").casefold() == category.casefold():
			books_to_return.append(book)

	return books_to_return


# GET Method - Get all books from a specific author using QUERY Parameter - "author"
@app.get("/books/byauthor/")
async def read_books_by_author_path(author: str):
	books_to_return = []
	for book in BOOKS:
		if book.get("author").casefold() == author.casefold():
			books_to_return.append(book)

	return books_to_return


# GET Method - Get all books from a PATH parameter - "book_author" and QUERY Parameter - "category"
@app.get("/books/{book_author}/")
async def read_books_by_author_category_by_query(book_author: str,  category: str):
	books_to_return = []
	for book in BOOKS:
		if book.get("author").casefold() == book_author.casefold() and book.get("category").casefold() == category.casefold():
			books_to_return.append(book)

	return books_to_return



# POST Method - Create new book
@app.post("/books/create_book")
async def create_book(new_book=Body()):
	BOOKS.append(new_book)



# PUT Method - Update book details
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
	for i in range(len(BOOKS)):
		if BOOKS[i].get("title").casefold() == updated_book.get("title").casefold():
			# BOOKS[i].update(updated_book)
			# OR
			BOOKS[i] = updated_book



# DELETE Method - Delete book
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
	for i in range(len(BOOKS)):
		if BOOKS[i].get("title").casefold() == book_title.casefold():
			BOOKS.pop(i)
			break