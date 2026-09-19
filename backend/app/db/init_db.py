import asyncio
from sqlalchemy import text
from app.db.session import engine
from app.db.base import Base
from app.models import *  # Register all models for metadata creation


async def init_db() -> None:
    async with engine.begin() as conn:
        # Enable pgvector extension inside PostgreSQL
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)
    print("Database tables & pgvector extension initialized successfully.")


if __name__ == "__main__":
    asyncio.run(init_db())