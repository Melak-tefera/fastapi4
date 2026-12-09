from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.user_model import User
from schemas.user_schema import  UserRead
from services.auth_getway import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])
@router.get("/me", response_model=UserRead)
def user_profile(current_user: User=Depends(get_current_user)):
    return current_user