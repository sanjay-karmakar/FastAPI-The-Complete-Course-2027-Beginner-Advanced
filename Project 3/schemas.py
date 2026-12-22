from pydantic import BaseModel, Field

# Pydantic Schema for Request Validation
class TodoRequest(BaseModel):
	title: str = Field(min_length=1)
	description: str | None = Field(default=None, max_length=100)
	priority: int | None = Field(default=1, gt=0, lt=6)
	complete: bool = Field(default=False)

	model_config = {
		"json_schema_extra": {
			"example": {
				"title": "Test Title",
				"description": "Test Description",
				"priority": 2,
				"complete": True,
			}
		}
	}
