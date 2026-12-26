from starlette import status
from .utils import *
from routers.admin import get_db, get_current_user

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


# Read all
def test_admin_read_all(test_todo):
	response = client.get("/admin/todo")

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



# Delete one - DELETE
def test_admin_delete_one(test_todo):
	response = client.delete("/admin/todo/1")

	assert response.status_code == status.HTTP_204_NO_CONTENT

	db = TestingSessionLocal()
	todo = db.query(models.Todos).filter(models.Todos.id == 1).first()
	assert todo is None