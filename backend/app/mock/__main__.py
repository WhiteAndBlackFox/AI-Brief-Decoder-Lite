import asyncio

from sqlalchemy import func, select

from app.db.session import async_session_factory
from app.mock import DecodeRunMockFactory, insert_mock_rows
from app.models import DecodeRun

_MOCK_COUNT = 15


async def main() -> None:
    async with async_session_factory() as session:
        existing_count = await session.scalar(select(func.count()).select_from(DecodeRun))
        if existing_count:
            print(f"skip: decode_runs already has {existing_count} row(s)")
            return

        runs = await insert_mock_rows(session, DecodeRunMockFactory(), _MOCK_COUNT)
        print(f"inserted {len(runs)} mock decode_runs")


if __name__ == "__main__":
    asyncio.run(main())
