from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, models
from app.dependencies import get_db
from app.core.security import hash_password

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=schemas.user.UserResponse)
def create_user(user: schemas.user.UserCreate, db: Session = Depends(get_db)):
    # Hash the password using the security module
    password_hash = hash_password(user.password)
    
    db_user = models.user.User(
        username=user.username,
        email=user.email,
        password_hash=password_hash
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
