from fastapi.testclient import TestClient

from database import Base, get_db

from main import app

from routers.auth import get_current_user

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

import pytest
import models
from starlette import status

# 1. Connect to your brand-new PostgreSQL test database
# (Replace 'root' if you used a different Postgres password)
DATABASE_URL = f"postgresql+psycopg://postgres:postgres@localhost:5432/python_todoapp_test"

engine = create_engine(DATABASE_URL)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Automatically create the 'users' and 'todos' tables inside python_todoapp_test
Base.metadata.create_all(bind=engine)


# 2. Fake database connection (points tests to python_todoapp_test instead of python_todoapp)
def override_get_db():
	db = TestingSessionLocal()
	try:
		yield db
	finally:
		db.close()


# 3. Fake logged-in user
def override_get_current_user():
	return { 'username': 'testuser', 'user_id': 1, 'role': 'admin' }


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)


@pytest.fixture
def test_todo():
	db = TestingSessionLocal()

	# Create user #1 first (required by PostgreSQL foreign key + non-nullable phone_number)
	user = models.Users(
		id=1,
		email="test@gmail.com",
		username="testuser",
		first_name="Test",
		last_name="User",
		password="hashedpassword",
		is_active=True,
		role="admin",
		phone_number="1234567890",
	)
	db.add(user)
	db.commit()

	# Create a sample todo linked to user #1
	todo = models.Todos(
		title="Learn to code!",
		description="Need to learn to code!",
		priority=2,
		complete=False,
		user_id=1,
	)
	db.add(todo)
	db.commit()
	db.close()

	yield todo  # <--- Runs the test function right here

	# Clean up both tables and reset ID counters after the test finishes
	with engine.connect() as connection:
		connection.execute(text("DELETE from todos"))
		connection.execute(text("DELETE from users"))
		connection.execute(text("ALTER SEQUENCE todos_id_seq RESTART WITH 1;"))
		connection.execute(text("ALTER SEQUENCE users_id_seq RESTART WITH 1;"))
		connection.commit()


def test_read_all(test_todo):
	response = client.get("/todos")
	assert response.status_code == status.HTTP_200_OK
	assert response.json() == [
		{
			"id": 1,
			"title": "Learn to code!",
			"description": "Need to learn to code!",
			"priority": 2,
			"complete": False,
			"user_id": 1
		}
	]
