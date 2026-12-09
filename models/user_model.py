from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int]= mapped_column(Integer,primary_key=True, index=True)
    name: Mapped[str]= mapped_column(String(100), nullable=True)
    username: Mapped[str]= mapped_column(String(100), nullable=False, unique=True, index=True)
    email:Mapped[str]= mapped_column(String(255), nullable=False, index=True, unique=True)
    password:Mapped[str]= mapped_column(String(255), nullable=False)
    