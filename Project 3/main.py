from typing import Annotated

from fastapi import FastAPI, Depends, HTTPException

from database import Base, engine, get_db
import models
from schemas import TodoRequest
from sqlalchemy.orm import Session
from starlette import status

# Creates all tables defined in models.py if they don't exist yet
Base.metadata.create_all(bind=engine)

# Reusable Dependency Annotation
db_dependency = Annotated[Session, Depends(get_db)]

app = FastAPI()


# READ ALL (GET) - Get all Todos
@app.get("/", status_code=status.HTTP_200_OK)
def read_all(db: db_dependency):
	return db.query(models.Todos).all()


# READ ONE BY ID (GET) - Get Todo by ID
@app.get("/todo/{todo_id}", status_code=status.HTTP_200_OK)
def read_todo(db: db_dependency, todo_id: int):
	todo_model = db.query(models.Todos).filter(models.Todos.id == todo_id).first()
	if todo_model is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Todo not found')
	return todo_model


# CREATE (POST) - Endpoint to add a new todo item to the database
@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(db: db_dependency, todo_request: TodoRequest):
	# Convert validated Pydantic data into a SQLAlchemy ORM model instance.
	# At this point, todo_model.id is None because MySQL hasn't saved it yet.
	todo_model = models.Todos(**todo_request.model_dump())

	# Stage the new record in the current database session (pending transaction)
	db.add(todo_model)

	# Execute the INSERT statement and permanently save the record to MySQL
	db.commit()

	# Reload the object from MySQL to fetch database-generated values (like the auto-incremented id)
	db.refresh(todo_model)

	# Return the newly created record (FastAPI automatically serializes it to JSON)
	return todo_model