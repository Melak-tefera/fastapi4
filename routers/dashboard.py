from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.user_model import User
from schemas.user_schema import  UserRead
from services.auth_getway import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])
@router.get("/dashboard")
def dashboard(current_user: User=Depends(get_current_user)):
    name= current_user.username
    email= current_user.email
    return {
        "message": f"Welcome back, {name}",
        "username": name,
        "email": email
    }