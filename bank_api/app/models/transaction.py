from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship

from datetime import datetime, UTC

from app.core.database import Base

class Transaction(Base):
  
  __tablename__ = "transactions"

  id = Column(Integer, primary_key=True, index=True)
  type = Column(String, nullable=False)
  amount = Column(Float, nullable=False)

  created_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(UTC)
  )

  account_id = Column(
    Integer,
    ForeignKey("accounts.id")
  )

  account = relationship(
    "Account",
    back_populates="transactions"
  )