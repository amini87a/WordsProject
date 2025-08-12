from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
import os

SQLALCHEMY_DATABASE_URI = "sqlite:///wordloop.db"
engine=create_engine(SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread": False})
session=sessionmaker(autoflush=False, autocommit=False ,bind=engine)
Base=declarative_base()
db=session()