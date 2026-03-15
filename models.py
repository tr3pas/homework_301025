from sqlalchemy import Column, Integer, String
from database import Base

class Participant(Base):
    __tablename__ = "participants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    event = Column(String)
    age = Column(Integer)