from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.db import DbSession
from app.models import DecodeRun
from app.providers import ProviderDep
from app.schemas import DecodeRequest, RunResponse
from app.services import decode_brief

router = APIRouter(prefix="/v1/briefs", tags=["briefs"])


@router.post("/decode", response_model=RunResponse)
async def decode(payload: DecodeRequest, db: DbSession, provider: ProviderDep) -> DecodeRun:
    return await decode_brief(db, provider, payload.text)


@router.get("/runs/{run_id}", response_model=RunResponse)
async def get_run(run_id: UUID, db: DbSession) -> DecodeRun:
    run = await db.get(DecodeRun, run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="Run not found")
    return run
