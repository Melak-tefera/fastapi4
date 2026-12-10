from sqlalchemy import String, Integer,Boolean, ForeignKey, false
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int]= mapped_column(Integer,primary_key=True, index=True )
    title: Mapped[str]= mapped_column(String(255),nullable=False )
    description: Mapped[str]= mapped_column(String(600), nullable=True)
    complete: Mapped[bool]= mapped_column(Boolean, default=False,server_default=false(),nullable=False)
    onwer_id: Mapped[int]= mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    