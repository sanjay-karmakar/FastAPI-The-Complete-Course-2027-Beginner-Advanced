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


# CREATE (POST)
@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(db: db_dependency, todo_request: TodoRequest):
	todo_model = models.Todos(**todo_request.model_dump())
	db.add(todo_model)
	db.commit()
	db.refresh(todo_model)
	return todo_model