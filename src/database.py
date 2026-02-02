import logging
from datetime import datetime

from sqlalchemy import NullPool, AsyncAdaptedQueuePool, BigInteger, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    create_async_engine,
    AsyncSession,
    AsyncEngine,
)
from sqlalchemy.orm import DeclarativeBase

from src.settings import settings

logger = logging.getLogger("database")


class Database:
    engine: AsyncEngine

    def __init__(self):
        db_connect_url: str = settings.db_url
        self.engine = create_async_engine(
            db_connect_url,
            pool_size=5,
            max_overflow=5,
            poolclass=AsyncAdaptedQueuePool,
            echo=False,
            echo_pool=False,
        )

    def get_session_maker(self) -> async_sessionmaker[AsyncSession]:
        return async_sessionmaker(self.engine, expire_on_commit=False, autoflush=False)


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)


class DateMixin:
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False), onupdate=func.now(), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False), nullable=False, server_default=func.now()
    )


database = Database()
session_maker = database.get_session_maker()
