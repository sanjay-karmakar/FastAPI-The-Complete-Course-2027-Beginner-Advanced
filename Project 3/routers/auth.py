import os
from datetime import timedelta, datetime, timezone
from typing import Annotated

import models
from database import get_db
from fastapi import FastAPI, Depends, HTTPException, APIRouter

from schemas import UserRequest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from starlette import status

from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError

SECRET_KEY = os.environ.get("SECRET_KEY")
ALGORITHM = os.environ.get("ALGORITHM")

router = APIRouter(
	prefix="/auth",
	tags=["auth"]
)

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="/auth/token")

# Reusable Database Dependency
db_dependency = Annotated[Session, Depends(get_db)]


@router.get("/users/", status_code=status.HTTP_200_OK)
async def get_users(db: db_dependency):
	users = db.query(models.Users).all()
	return users


# Create a new user
@router.post("/create-user", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency, user_request: UserRequest):
	# Map validated Pydantic fields to the SQLAlchemy Users model
	#    and hash the plain-text password before saving
	user_model = models.Users(
		username=user_request.username,
		email=user_request.email,
		first_name=user_request.first_name,
		last_name=user_request.last_name,
		password=bcrypt_context.hash(user_request.password),
		role=user_request.role,
		is_active=True,
		phone_number=user_request.phone_number
	)

	try:
		db.add(user_model)
		db.commit()
		db.refresh(user_model)

	except IntegrityError:
		db.rollback()
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")


# Helper 1: Verify username and password against MySQL
def authenticate_user(username: str, password: str, db: db_dependency):
	user = db.query(models.Users).filter(models.Users.username == username).first()
	if not user:
		return None
	if not bcrypt_context.verify(password, user.password):
		return None

	return user


# Helper 2: Create a signed JWT containing user details and expiration time
def create_access_token(username: str, user_id: int, role: str | None, expires_delta: timedelta):
	payload = {
		'sub': username,
		'id': user_id,
		'role': role,
		'exp': datetime.now(timezone.utc) + expires_delta
	}
	return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]):
	try:
		payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

		username: str = payload.get("sub")
		user_id: int = payload.get("id")
		user_role: str = payload.get("role")

		if not username or not user_id:
			raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

		return {'username': username, 'user_id': user_id, 'user_role': user_role}
	except JWTError:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user")


@router.post("/token", status_code=status.HTTP_200_OK)
def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
	user = authenticate_user(form_data.username, form_data.password, db)
	if not user:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect username or password")
	else:
		token = create_access_token(username=user.username, user_id=user.id, role=user.role,
		                            expires_delta=timedelta(minutes=30))
		return {"access_token": token, "token_type": "bearer"}
