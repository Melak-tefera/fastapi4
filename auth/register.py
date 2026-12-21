from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from models.user_model import User
from schemas.user_schema import UserCreate, UserRead
from database import get_db
from services.security import hashpasword, verify_password
from services.verification_service import send_verification_email
from services.email_token_service import verify_verification_token


router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(data: UserCreate, backgroud_task:BackgroundTasks, db:Session= Depends(get_db)):
    existing_user= db.query(User).filter(User.email==data.email).first()
    if existing_user:
        raise HTTPException(status_code=409,detail="Email already registered")
    hased_password= hashpasword(data.password)
    user= User(name=data.name,username=data.user_name, email=data.email, password=hased_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    backgroud_task.add_task(send_verification_email, user.email)
    return {"status:": "user registerd", "verify": "check your email"}

@router.get("/verfy-email")
def verfy_email(token: str,db: Session = Depends(get_db)):
    
    email= verify_verification_token(token)
    if not email:
        raise HTTPException(status_code=400,detail="Invalid or expired verification link")
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    if user.is_verified:
        return {"message": "Email already verified"}
    user.is_verified = True
    db.commit()
    return {"message": "Email verified successfully"}