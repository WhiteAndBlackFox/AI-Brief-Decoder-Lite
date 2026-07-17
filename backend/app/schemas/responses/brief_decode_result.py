from pydantic import BaseModel

from app.schemas.responses.risk import Risk


class BriefDecodeResult(BaseModel):
    summary: str
    goals: list[str]
    deliverables: list[str]
    constraints: list[str]
    risks: list[Risk]
    clarifying_questions: list[str]
    recommended_next_action: str
