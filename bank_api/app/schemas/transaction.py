from pydantic import BaseModel
from datetime import datetime, UTC

class TransactionCreate(BaseModel):

  amount: float

class TransactionResponse(BaseModel):

  id: int
  type: str
  amount: float
  created_at: datetime

  class Config:
    from_attributes = True