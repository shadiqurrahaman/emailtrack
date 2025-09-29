from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from models import User
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Pydantic schema
class UserCreate(BaseModel):
    email: str

class UserRead(BaseModel):
    id: int
    email: str

    class Config:
        orm_mode = True

# POST /users/ -> create new user
@router.post("/users/", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = User(email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# GET /users/ -> list all users
@router.get("/users/", response_model=List[UserRead])
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users
