from sqlalchemy.ext.asyncio import AsyncSession

from app.mock.base import MockFactory


async def insert_mock_rows[T](
    session: AsyncSession, factory: MockFactory[T], count: int
) -> list[T]:
    rows = factory.build_many(count)
    session.add_all(rows)
    await session.commit()
    return rows
