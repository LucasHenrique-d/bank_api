from fastapi import (
  APIRouter,
  Depends,
  HTTPException,
  status
)

from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select

from fastapi.security import OAuth2PasswordRequestForm

from app.core.database import get_db

from app.models.user import User

from app.schemas.user import (
    UserCreate,
    UserResponse
)

from app.models.account import Account

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post(
  "/register",
  response_model=UserResponse,
  status_code=status.HTTP_201_CREATED
)
async def register(
  user: UserCreate,
  db: AsyncSession = Depends(get_db)
):
  
  query = select(User).where(
    User.username == user.username
  )

  result = await db.execute(query)

  existing_user = result.scalar_one_or_none()

  if existing_user:

    raise HTTPException(
      status_code=400,
      detail="Usuário já existe"
    )
  
  new_user = User (
    username=user.username,
    password=hash_password(user.password)
  )
  
  db.add(new_user)

  await db.commit()

  await db.refresh(new_user)

  new_account = Account(
    user_id=new_user.id
  )

  db.add(new_account)

  await db.commit()

  return new_user


@router.post("/login")

async def login(
  form_data: OAuth2PasswordRequestForm = Depends(),
  db: AsyncSession = Depends(get_db)
):
  
  query = select(User).where(
    User.username == form_data.username
  )

  result = await db.execute(query)

  user = result.scalar_one_or_none()

  if not user:

    raise HTTPException(
      status_code=401,
      detail="Credenciais inválidas"
    )
  
  valid_password = verify_password(
    form_data.password,
    str(user.password)
  )

  if not valid_password:

    raise HTTPException(
      status_code=401,
      detail="Credenciais inválidas"
    )
  
  token = create_access_token(
    {"sub": str(user.id)}
  )

  return {
    "access_token": token,
    "token_type": "bearer"
  }

  