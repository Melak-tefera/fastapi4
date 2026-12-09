import os
from fastapi.security import OAuth2PasswordBearer
from dotenv import load_dotenv
import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timezone, timedelta
from pwdlib import PasswordHash

load_dotenv()
SECRETE_KEY= os.getenv("SECRET_KEY")
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES= 30

password_hash= PasswordHash.recommended()

def hashpasword(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain_password:str, hashed_password:str)->bool:
    return password_hash.verify(plain_password, hashed_password)

def create_access_token(user_id:int)->str:
    expire= datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload= {
        "sub": str(user_id),
        "exp": expire
    }
    token= jwt.encode(payload, SECRETE_KEY, ALGORITHM)
    return token    

oauth2_scheme= OAuth2PasswordBearer(tokenUrl="/auth/login")

def verify_access_token(token:str):
    
    try:
        
        payload= jwt.decode(token, SECRETE_KEY,algorithms=[ALGORITHM])
        user_id=payload.get("sub")
        if user_id is None:
            return None
        return int(user_id)
    except (InvalidTokenError, ValueError, TypeError):
        return None