from sqlalchemy import Column,Integer,String,Float
from app.database import Base

class User(Base):
    __tablename__ = "user"

    id = Column(Integer,primary_key=True)
    user_id = Column(String(50),unique=True,nullable=False)
    total_amount = Column(Float,default=0)
    trans_count = Column(Integer,default=0)
    score = Column(Float,default=0)
