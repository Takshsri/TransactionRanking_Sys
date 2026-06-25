from pydantic import BaseModel,Field

class TransactionRequest(BaseModel):
    transaction_id : str
    user_id :str
    amount:float=Field(gt=0,description="Transaction must be positive")
