from pydantic import BaseModel, EmailStr
import enum

class Role(str, enum.Enum):
    admin = "admin"
    author = "author"
    reader = "reader"

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: Role

    class Config:
        orm_mode = True
