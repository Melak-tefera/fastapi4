from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from models.user_model import User
from database import get_db
from services.security import verify_access_token, oauth2_scheme
def get_current_user(token: str=Depends(oauth2_scheme), db: Session=Depends(get_db)):
    user_id= verify_access_token(token)
    if user_id is None:
        raise HTTPException(status_code=401, detail="Invalid or expired toke")
    user= db.query(User).filter(User.id==user_id).first()
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user
