from sqlalchemy import Column,String,Integer,ForeignKey,Date
from Core.database import Base
from sqlalchemy.orm import relationship
from modals import Words

class Words(Base):
    __tablename__ = "Words"
    
    Word_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("Users.id"))
    WordName = Column(String, nullable=False)
    WordMeaning = Column(String)
    WordExamples = Column(String)
    status = Column(Integer, default=0)
    
    user = relationship("Users", back_populates="words")
