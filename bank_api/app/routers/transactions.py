from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select

from sqlalchemy.orm import selectinload

from app.core.database import get_db

from app.core.deps import get_current_user

from app.models.user import User

from app.models.account import Account

from app.models.transaction import Transaction

from app.schemas.transaction import (
    TransactionCreate,
    TransactionResponse
)

from app.schemas.account import AccountResponse

router = APIRouter(
  prefix="/transactions",
  tags = ["Transactions"]
)

@router.post(
  "/deposit",
  response_model = TransactionResponse
)

async def deposit(
  data: TransactionCreate,
  db: AsyncSession = Depends(get_db),
  current_user: User = Depends(get_current_user)
):
  
  if data.amount <= 0:
    
    raise HTTPException(
      status_code=400,
      detail="Valor inválido"
    )
  
  query = select(Account).where(
    Account.user_id == current_user.id
  )

  result = await db.execute(query)

  account = result.scalar_one_or_none()

  if not account:

    raise HTTPException(
      status_code=404,
      detail="Conta não encontrada"
    )

  account.balance += data.amount

  transaction = Transaction(
    type="deposit",
    amount=data.amount,
    account_id=account.id
  )

  db.add(account)
  db.add(transaction)

  await db.commit()
  await db.refresh(transaction)
  
  return transaction


@router.post(
  "/withdraw",
  response_model=TransactionResponse
)

async def withdraw(
  data: TransactionCreate,
  db: AsyncSession = Depends(get_db),
  current_user: User = Depends(get_current_user)
):
  
  if data.amount <= 0:

    raise HTTPException(
      status_code=400,
      detail="Valor inválido"
    )
  
  query = select(Account).where(
    Account.user_id == current_user.id
  )

  result = await db.execute(query)

  account = result. scalar_one_or_none()

  if not account:

    raise HTTPException(
      status_code=404,
      detail="Conta não encontrada"
    )

  if account.balance < data.amount:

    raise HTTPException(
      status_code=400,
      detail="Saldo insuficiente"
    )
  
  account.balance -= data.amount

  transaction = Transaction(
    type = "withdraw",
    amount = data.amount,
    account_id=account.id
  )

  db.add(account)
  db.add(transaction)

  await db.commit()
  await db.refresh(transaction)

  return transaction


@router.get(
  "/statement",
  response_model=AccountResponse
)

async def get_statement(
  db: AsyncSession = Depends(get_db),
  current_user: User = Depends(get_current_user)
):
  
  query = (
    select(Account)
    .options(
      selectinload(Account.transactions)
    )
    .where(
      Account.user_id == current_user.id
    )
  )

  result = await db.execute(query)

  account = result.scalar_one_or_none()

  if not account:

    raise HTTPException(
      status_code=404,
      detail="Conta não encontrada"
    )

  return account