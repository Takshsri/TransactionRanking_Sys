from sqlalchemy import Column,Integer,Float,String,DateTime
from datetime import datetime
from app.database import Base

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer,primary_key=True)
    transaction_id = Column(String(50),unique=True,nullable=False)
    user_id = Column(String(50),nullable=False)
    amount = Column(Float,nullable=False)
    created_at = Column(DateTime,default=datetime.utcnow)

