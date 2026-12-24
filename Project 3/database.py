import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()

DB_TYPE = os.environ.get("DB_TYPE", "mysql").lower()
DB_HOST = os.environ.get("DB_HOST")
DB_USER = os.environ.get("DB_USER")
DB_PASS = os.environ.get("DB_PASS")
DB_NAME = os.environ.get("DB_NAME")

# Formats "user:pass@" if password exists, or "user@" if password is blank
auth = f"{DB_USER}:{DB_PASS}" if DB_PASS else DB_USER

if DB_TYPE in ("postgres", "postgresql"):
	DB_PORT = os.environ.get("DB_PORT", 5432)
	DATABASE_URL = f"postgresql+psycopg://{auth}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
else:
	DB_PORT = os.environ.get("DB_PORT", 3306)
	DATABASE_URL = f"mysql+pymysql://{auth}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Create an engine
engine = create_engine(
	DATABASE_URL,
	pool_pre_ping=True,	# Using pool_pre_ping=True in SQLAlchemy prevents database crashes caused by stale or dropped connections.
)

# Create database session
# autocommit=False, autoflush=False => prevent transaction to commit automatically, so that we have the full control
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
	pass

# Dependency to get a database session per request
def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()