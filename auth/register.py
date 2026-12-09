from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.user_model import User
from schemas.user_schema import UserCreate, UserRead
from database import get_db
from services.security import hashpasword, verify_password

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(data: UserCreate, db:Session= Depends(get_db)):
    existing_user= db.query(User).filter(User.email==data.email).first()
    if existing_user:
        raise HTTPException(status_code=409,detail="Email already registered")
    hased_password= hashpasword(data.password)
    user= User(name=data.name,username=data.user_name, email=data.email, password=hased_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"status:": "user registerd"}