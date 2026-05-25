from pydantic import BaseModel

from app.schemas.transaction import (
    TransactionResponse
)

from typing import List


class AccountResponse(BaseModel):

    id: int
    balance: float

    transactions: List[TransactionResponse]

    class Config:
        from_attributes = True