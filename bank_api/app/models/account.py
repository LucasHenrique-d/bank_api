# from sqlalchemy import (
#   Column,
#   Integer,
#   Float,
#   ForeignKey
# )

# from sqlalchemy.orm import relationship

# from app.core.database import Base

# class Account(Base):

#   __tablename__ = "accounts"

#   id = Column(Integer, primary_key=True, index=True)
#   balance = Column(Float, default=0)

#   user_id = Column(
#     Integer,
#     ForeignKey("users.id")
#   )

#   user = relationship(
#     "User",
#     back_populates="account"
#   )

#   transactions = relationship(
#     "Transaction",
#     back_populates="account"
#   )

from sqlalchemy import Float, ForeignKey
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.core.database import Base


class Account(Base):

    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    balance: Mapped[float] = mapped_column(
        Float,
        default=0
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    user = relationship(
        "User",
        back_populates="account"
    )

    transactions = relationship(
        "Transaction",
        back_populates="account"
    )