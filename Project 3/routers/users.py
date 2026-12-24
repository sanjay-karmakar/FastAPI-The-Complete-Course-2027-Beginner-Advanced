from typing import Annotated

from fastapi import APIRouter, HTTPException, Depends

import models

from database import get_db
from passlib.context import CryptContext
from schemas import UserRequest, UserVerification
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from starlette import status
from .auth import get_current_user

router = APIRouter(
	prefix="/user",
	tags=["user"]
)

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[str, Depends(get_current_user)]

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.get("/get_user", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency):
	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
		                    detail="Authentication credentials were not provided")

	return db.query(models.Users).filter(models.Users.id == user.get("user_id")).first()


@router.put("/change-password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_dependency, user_verification: UserVerification):
	if user is None:
		raise HTTPException(status_code=401, detail="Authentication credentials were not provided")

	user_model = db.query(models.Users).filter(models.Users.id == user.get("user_id")).first()

	if not bcrypt_context.verify(user_verification.password, user_model.password):
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
		                    detail="Authentication credentials were not provided")

	user_model.password = bcrypt_context.hash(user_verification.new_password)

	try:
		db.add(user_model)
		db.commit()
	except IntegrityError:
		db.rollback()
		raise HTTPException(status_code=400, detail="Something went wrong!")


@router.put("/change-phone/{phone_number}", status_code=status.HTTP_204_NO_CONTENT)
async def change_phone(user: user_dependency, db: db_dependency, phone_number: str):
	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication credentials were not provided")

	user_model = db.query(models.Users).filter(models.Users.id == user.get("user_id")).first()
	user_model.phone_number = phone_number

	try:
		db.add(user_model)
		db.commit()
	except IntegrityError:
		db.rollback()
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Something went wrong!")