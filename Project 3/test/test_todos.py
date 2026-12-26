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
def test_todo():	# Execution Order: 2
	db = TestingSessionLocal()	# Execution Order: 3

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
	db.commit()		# Execution Order: 4

	# Create a sample todo linked to user #1
	todo = models.Todos(
		title="Learn to code!",
		description="Need to learn to code!",
		priority=2,
		complete=False,
		user_id=1,
	)
	db.add(todo)
	db.commit()		# Execution Order: 5
	db.close()		# Execution Order: 6

	yield todo  # Execution Order: 7, Hits yield todo, pauses test_todo(), and hands todo over to test_read_all

	# Execution Order: 11, Once test_read_all finishes (even if an assert failed),
	# pytest jumps back into test_todo() right after yield todo

	# Clean up both tables and reset ID counters after the test finishes
	with engine.connect() as connection:	# Execution Order: 12
		connection.execute(text("DELETE from todos"))	# Execution Order: 13
		connection.execute(text("DELETE from users"))	# Execution Order: 14
		connection.execute(text("ALTER SEQUENCE todos_id_seq RESTART WITH 1;"))	# Execution Order: 15
		connection.execute(text("ALTER SEQUENCE users_id_seq RESTART WITH 1;"))	# Execution Order: 16
		connection.commit()		# Execution Order: 17


# Read all
def test_read_all(test_todo):	# Execution Order: 1
	response = client.get("/todos")		# Execution Order: 8
	assert response.status_code == status.HTTP_200_OK	# Execution Order: 9
	assert response.json() == [
		{
			"id": 1,
			"title": "Learn to code!",
			"description": "Need to learn to code!",
			"priority": 2,
			"complete": False,
			"user_id": 1
		}
	]	# Execution Order: 10


# Read one
def test_read_one(test_todo):
	response = client.get("/todos/1")
	assert response.status_code == status.HTTP_200_OK
	assert response.json() == {
		"id": 1,
		"title": "Learn to code!",
		"description": "Need to learn to code!",
		"priority": 2,
		"complete": False,
		"user_id": 1
	}



# Read one - NOT FOUND
def test_read_one_not_found(test_todo):
	response = client.get("/todos/999")
	assert response.status_code == status.HTTP_404_NOT_FOUND
	assert response.json() == {'detail': 'Todo not found'}



# Create one - POST
def test_create_todo(test_todo):
	request_data = {
		"title": "New todo!",
		"description": "New todo description!",
		"priority": 5,
		"complete": False,
		"user_id": 1
	}

	response = client.post("/todos/create-todo", json=request_data)
	assert response.status_code == status.HTTP_201_CREATED

	db = TestingSessionLocal()
	todo = db.query(models.Todos).filter(models.Todos.id == 2).first()
	db.close()

	assert todo.title == request_data.get("title")
	assert todo.description == request_data.get("description")
	assert todo.priority == request_data.get("priority")
	assert todo.complete == request_data.get("complete")
	assert todo.user_id == request_data.get("user_id")



# Update one - PUT
def test_update_todo(test_todo):
	request_data = {
		"title": "New updated todo!",
		"description": "Updated description!",
		"priority": 4,
		"complete": True,
	}

	response = client.put("/todos/update-todo/1", json=request_data)
	assert response.status_code == status.HTTP_204_NO_CONTENT

	db = TestingSessionLocal()
	todo = db.query(models.Todos).filter(models.Todos.id == 1).first()
	db.close()

	assert todo.title == request_data.get("title")
	assert todo.description == request_data.get("description")
	assert todo.priority == request_data.get("priority")
	assert todo.complete == request_data.get("complete")



# Update one (Not found) - PUT
def test_update_todo_not_found(test_todo):
	request_data = {
		"title": "New updated todo!",
		"description": "Updated description!",
		"priority": 4,
		"complete": True,
	}

	response = client.put("/todos/update-todo/999", json=request_data)
	assert response.status_code == status.HTTP_404_NOT_FOUND
	assert response.json() == {'detail': 'Todo not found'}



# Delete one - DELETE
def test_delete_one(test_todo):
	response = client.delete("/todos/delete-todo/1")
	assert response.status_code == status.HTTP_204_NO_CONTENT

	db = TestingSessionLocal()
	todo = db.query(models.Todos).filter(models.Todos.id == 1).first()
	db.close()

	assert todo is None



# Delete one (Not Found) - DELETE
def test_delete_one_not_found(test_todo):
	response = client.delete("/todos/delete-todo/999")
	assert response.status_code == status.HTTP_404_NOT_FOUND
	assert response.json() == {'detail': 'Todo not found'}
