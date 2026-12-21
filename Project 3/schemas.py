from pydantic import BaseModel, Field
from typing import Optional


# Pydantic Schema for Request Validation
class TodoRequest(BaseModel):
	title: str = Field(min_length=3)
	description: str | None = Field(default=None, max_length=100)
	priority: int | None = Field(default=1, gt=0, lt=6)
	complete: bool = False

	model_config = {
		"json_schema_extra": {
			"example": {
			  "title": "Test Title 1",
			  "description": "Test Description 1",
			  "priority": 1,
			  "complete": False
			}
		}
	}