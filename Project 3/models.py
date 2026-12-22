from database import Base
from sqlalchemy import Column, Integer, String, Boolean


class Todos(Base):
	__tablename__ = "todos"

	id = Column(Integer, primary_key=True, autoincrement=True, index=True)
	title = Column(String(255), unique=True, nullable=False)
	description = Column(String(255), nullable=True)
	priority = Column(Integer, nullable=False)
	complete = Column(Boolean, default=False)