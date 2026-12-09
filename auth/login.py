from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from models.user_model import User
from schemas.login_schema import LoginRequest, TokenResponse
from database import get_db
from services.security import verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=TokenResponse)

def login(data:OAuth2PasswordRequestForm=Depends(),db: Session=Depends(get_db)):
    
    user= db.query(User).filter(User.email==data.username).first()
    
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    access_token= create_access_token(user.id)
    
    return{
        "access_token":access_token,
        "token_type":"bearer"
    }