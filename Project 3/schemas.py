from pydantic import BaseModel, Field


# Pydantic Schema for Request Validation
class UserRequest(BaseModel):
	email: str = Field(min_length=1, max_length=255)
	username: str = Field(min_length=1, max_length=255)
	password: str = Field(min_length=1, max_length=255)
	first_name: str = Field(min_length=1, max_length=255)
	last_name: str = Field(min_length=1, max_length=255)
	is_active: bool = Field(default=True)
	role: str | None = Field(default=None)
	phone_number: str = Field(min_length=1, max_length=255)

	# model_config = {
	# 	"json_schema_extra": {
	# 		"example": {
	# 			"email": "test@gmail.com",
	# 			"username": "test",
	# 			"first_name": "test",
	# 			"last_name": "test",
	# 			"password": "12345678",
	# 		}
	# 	}
	# }


# Pydantic Schema for Request Validation
class UserVerification(BaseModel):
	password: str
	new_password: str = Field(min_length=8)


# Pydantic Schema for Request Validation
class TodoRequest(BaseModel):
	title: str = Field(min_length=1)
	description: str | None = Field(default=None, max_length=100)
	priority: int | None = Field(default=1, gt=0, lt=6)
	complete: bool = Field(default=False)

	# model_config = {
	# 	"json_schema_extra": {
	# 		"example": {
	# 			"title": "Test Title",
	# 			"description": "Test Description",
	# 			"priority": 2,
	# 			"complete": True,
	# 		}
	# 	}
	# }
