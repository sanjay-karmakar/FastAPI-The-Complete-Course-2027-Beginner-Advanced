import models
from starlette import status
from .utils import *
from routers.todos import get_db, get_current_user

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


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
