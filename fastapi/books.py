from fastapi import FastAPI

app = FastAPI()

# First API endpoint
@app.get("/")
async def first_api():
	return {
		"status": "success",
		"message": "Hello World!"
	}