from fastapi import FastAPI

from app.routers import (
  auth,
  transactions
)


app = FastAPI(
  title="Bank API",
  description="API bancária com FastAPI",
  version="1.0.0"
)

app.include_router(auth.router)

app.include_router(transactions.router)

@app.get("/")
async def root():
  return {"message": "API funcionando"}