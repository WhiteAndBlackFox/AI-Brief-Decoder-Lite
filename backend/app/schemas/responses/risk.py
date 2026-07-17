from pydantic import BaseModel

from app.enums import Severity


class Risk(BaseModel):
    risk: str
    severity: Severity
    reason: str
