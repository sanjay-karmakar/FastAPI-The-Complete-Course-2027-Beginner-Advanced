from fastapi import FastAPI

from database import engine, Base, get_db
import models	# 👈 Crucial: Python must load models.py so Base knows your tables exist

# Creates all tables defined in models.py if they don't exist yet
Base.metadata.create_all(bind=engine)


app = FastAPI()