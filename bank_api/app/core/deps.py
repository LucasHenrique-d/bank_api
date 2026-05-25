from fastapi import (
    Depends,
    HTTPException,
    status
)

from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.core.config import settings
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(
  tokenUrl="/auth/login"
)

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
):
  
  credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail= "Token inválido"
  )

  try:

    payload = jwt.decode (
      token,
      settings.SECRET_KEY,
      algorithms=[settings.ALGORITHM]
    )

    user_id = payload.get("sub")

    if not user_id:
      raise credentials_exception
    
  except JWTError:
    raise credentials_exception
  
  query = select(User).where(
    User.id == int(user_id)
  )

  result = await db.execute(query)

  user = result.scalar_one_or_none()

  if not user:
    raise credentials_exception
  
  return user