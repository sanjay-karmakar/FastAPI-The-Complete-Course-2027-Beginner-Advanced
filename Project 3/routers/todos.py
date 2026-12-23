from typing import Annotated

from fastapi import Depends, Path, HTTPException, APIRouter

from database import Base, engine, get_db
from schemas import TodoRequest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from starlette import status
import models

# The dot (.) in from .auth import get_current_user signals a relative import—it tells Python to look for auth.py
# inside the exact same package folder (routers/) as the current file (todos.py).
from .auth import get_current_user


router = APIRouter(
	prefix="/todos",
	tags=['todos']
)


# Reusable Dependency Annotation
db_dependency = Annotated[Session, Depends(get_db)]

# creates a reusable type alias that instructs FastAPI to run get_current_user before a route executes and
# pass the returned user dictionary into your endpoint.

# Annotated[...] (from Python's built-in typing module):

# Depends(get_current_user): Tells FastAPI to execute your get_current_user function automatically
# whenever a route using this dependency is called.
user_dependency = Annotated[dict, Depends(get_current_user)]


# READ ALL (GET) - Get all Todos
@router.get("/", status_code=status.HTTP_200_OK)
def read_all(db: db_dependency):
	return db.query(models.Todos).all()


# READ ALL (GET) - Get all Todos
@router.get("/by-logged-in-user", status_code=status.HTTP_200_OK)
def read_all_by_logged_in_user(user: user_dependency, db: db_dependency):
	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication Failed!")

	return db.query(models.Todos).filter(models.Todos.user_id == user.get("user_id")).all()


# READ ONE BY ID (GET) - Get Todo by ID
@router.get("/{todo_id}", status_code=status.HTTP_200_OK)
def read_one(db: db_dependency, todo_id: int = Path(gt=0)):
	todo_model = db.query(models.Todos).filter(models.Todos.id == todo_id).first()
	if todo_model is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Todo not found')
	return todo_model


# READ ONE BY ID and USER ID (GET) - Get Todo by ID
@router.get("/by-logged-in-user/{todo_id}", status_code=status.HTTP_200_OK)
def read_one_by_logged_in_user(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication Failed!")

	todo_model = (db.query(models.Todos).filter(models.Todos.id == todo_id)
				  .filter(models.Todos.user_id == user.get("user_id")).first())
	if todo_model is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Todo not found')
	return todo_model


# CREATE (POST) - Endpoint to add a new todo item to the database
@router.post("/create-todo", status_code=status.HTTP_201_CREATED)
def create_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest):

	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication failed!")

	# Convert validated Pydantic data into a SQLAlchemy ORM model instance.
	# At this point, todo_model.id is None because MySQL hasn't saved it yet.
	todo_model = models.Todos(**todo_request.model_dump(), user_id=user.get("user_id"))

	# Stage the new record in the current database session (pending transaction)
	db.add(todo_model)

	# Execute the INSERT statement and permanently save the record to MySQL
	db.commit()

	# Reload the object from MySQL to fetch database-generated values (like the auto-incremented id)
	db.refresh(todo_model)

	# Return the newly created record (FastAPI automatically serializes it to JSON)
	return todo_model


# UPDATE (PUT) - Endpoint to update a todo item to the database
@router.put("/update-todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def update_todo(db: db_dependency, todo_request: TodoRequest, todo_id: int = Path(gt=0)):
	# Fetch the existing record from MySQL
	todo_model = db.query(models.Todos).filter(models.Todos.id == todo_id).first()

	# Return 404 if the ID doesn't exist
	if todo_model is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found.")

	# Overwrite the existing fields with the validated request data
	todo_model.title = todo_request.title
	todo_model.description = todo_request.description
	todo_model.priority = todo_request.priority
	todo_model.complete = todo_request.complete

	# Stage and save the updated record to MySQL
	try:
		db.add(todo_model)
		db.commit()
	except IntegrityError:
		db.rollback()
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="A todo with this title already exists.")


# DELETE (DELETE) - Delete an existing todo by ID
@router.delete("/delete-todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(db: db_dependency, todo_request: TodoRequest, todo_id: int = Path(gt=0)):
	# Fetch the existing record from MySQL
	todo_model = db.query(models.Todos).filter(models.Todos.id == todo_id).first()

	# Return 404 if the ID doesn't exist
	if todo_model is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found.")

	# Stage the record for deletion and commit the change to MySQL
	db.delete(todo_model)
	db.commit()

