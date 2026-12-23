from fastapi import FastAPI
from database import Base, engine
from routers import auth, todos, admin, users

app = FastAPI()


# Creates all tables defined in models.py if they don't exist yet
Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)