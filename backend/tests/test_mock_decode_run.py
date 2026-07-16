from sqlalchemy import select

from app.enums import RunStatus
from app.mock import DecodeRunMockFactory, insert_mock_rows
from app.models import DecodeRun


def test_decode_run_factory_builds_requested_count():
    runs = DecodeRunMockFactory().build_many(20)

    assert len(runs) == 20
    assert all(run.status in {RunStatus.succeeded, RunStatus.failed} for run in runs)
    assert {run.id for run in runs}.__len__() == 20


def test_decode_run_factory_succeeded_runs_carry_structured_result():
    runs = DecodeRunMockFactory().build_many(30)

    succeeded = [run for run in runs if run.status == RunStatus.succeeded]
    failed = [run for run in runs if run.status == RunStatus.failed]

    assert succeeded, "expected at least one succeeded run in a 30-run sample"
    assert failed, "expected at least one failed run in a 30-run sample"
    assert all(run.structured_result is not None for run in succeeded)
    assert all(run.error_code is None for run in succeeded)
    assert all(run.structured_result is None for run in failed)
    assert all(run.error_code is not None for run in failed)


async def test_insert_mock_rows_persists_to_db(db_session):
    runs = await insert_mock_rows(db_session, DecodeRunMockFactory(), 10)

    assert len(runs) == 10

    stored = (await db_session.execute(select(DecodeRun))).scalars().all()
    assert len(stored) == 10
