import asyncio

from app.core.database import engine, Base

from app.models.account import Account
from app.models.transaction import Transaction


async def create_tables():

    async with engine.begin() as conn:

        await conn.run_sync(
            Base.metadata.create_all
        )


asyncio.run(create_tables())