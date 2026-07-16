from pydantic import BaseModel


class ProviderResult(BaseModel):
    raw_text: str
