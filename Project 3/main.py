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


# Get all records
@app.get("/", status_code=status.HTTP_200_OK)
def read_all(db: db_dependency):
	return db.query(models.Todos).all()