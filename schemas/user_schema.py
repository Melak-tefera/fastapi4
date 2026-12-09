from pydantic import BaseModel, EmailStr, ConfigDict, Field

class UserCreate(BaseModel):
    name:str 
    user_name:str= Field(min_length=3, max_length=50)
    email: EmailStr
    password: str= Field(min_lenght=8)

class UserRead(BaseModel):
    id: int
    name: str
    username: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)