from sqlalchemy import Column,String,Integer,Date
from sqlalchemy.orm import relationship
from Core.database import Base



class Users(Base):
    __tablename__ = "Users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String)
    password = Column(String)
    join_day = Column(Date, nullable=True)
    status = Column(Integer, default=0)
    signup_date = Column(Date)
    
    words = relationship("Words", back_populates="user")