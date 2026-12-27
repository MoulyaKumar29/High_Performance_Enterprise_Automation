
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

from src.config import settings


DATABASE_URL = settings.DATABASE_URL

engine = create_async_engine(
    DATABASE_URL,
    echo=settings.DEBUG
)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()


async def get_db():

    async with AsyncSessionLocal() as session:
        yield session


async def create_tables():

    async with engine.begin() as connection:

        await connection.run_sync(Base.metadata.create_all)

        # Create indexes for existing tables
        await connection.run_sync(
            lambda sync_connection: [
                index.create(sync_connection, checkfirst=True)
                for table in Base.metadata.tables.values()
                for index in table.indexes
            ]
        )
