from typing import Annotated
from uuid import UUID

from fastapi import Depends
from pydantic import BaseModel


class GetRunRequest(BaseModel):
    run_id: UUID


def get_run_request(run_id: UUID) -> GetRunRequest:
    return GetRunRequest(run_id=run_id)


GetRunRequestDep = Annotated[GetRunRequest, Depends(get_run_request)]
