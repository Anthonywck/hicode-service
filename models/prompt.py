# models/prompt.py
from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Prompt(Base):
    __tablename__ = "prompt"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    type = Column(String(100), index=True, nullable=False)
    prompt = Column(Text, nullable=False)
    slot = Column(String(500), nullable=True) 