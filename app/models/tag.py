from sqlalchemy import Column, Integer, String
from app.database import Base
from datetime import datetime

class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
