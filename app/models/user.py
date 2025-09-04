from sqlalchemy import Column, Integer, String, DateTime, Enum
from app.database import Base
from datetime import datetime
import enum

class Role(enum.Enum):
    admin = "admin"
    author = "author"
    reader = "reader"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(Role), default=Role.reader)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now)
