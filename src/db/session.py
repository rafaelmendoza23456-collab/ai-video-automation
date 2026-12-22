from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from core.config import Settings


def create_session_factory(settings: Settings) -> async_sessionmaker[AsyncSession]:
    url = settings.database_url
    database_url = url.get_secret_value() if url else "sqlite+aiosqlite:///./data/app.db"
    engine = create_async_engine(database_url, future=True)
    return async_sessionmaker(engine, expire_on_commit=False)


async def database_session(
    session_factory: async_sessionmaker[AsyncSession],
) -> AsyncIterator[AsyncSession]:
    async with session_factory() as session:
        yield session
