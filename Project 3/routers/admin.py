from typing import Annotated

from database import get_db
from fastapi import APIRouter, Depends, HTTPException, Path

import models
from sqlalchemy.orm import Session
from starlette import status

from .auth import get_current_user


router = APIRouter(
	prefix="/admin",
	tags=["admin"]
)

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[str, Depends(get_current_user)]


@router.get("/todos", status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency, db: db_dependency):
	if user is None or user.get("user_role") != 'admin':
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication Failed, you do not have sufficient privileges")

	all_todos = db.query(models.Todos).filter(models.Todos.user_id == user.get("user_id")).all()
	return all_todos


@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_one_by_admin(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
	if user is None or user.get("user_role") != 'admin':
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication Failed, you do not have sufficient privileges")

	todo = db.query(models.Todos).filter(models.Todos.id == todo_id).first()

	# Return 404 if the ID doesn't exist
	if todo is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found.")

	# Stage the record for deletion and commit the change to MySQL
	db.delete(todo)
	db.commit()