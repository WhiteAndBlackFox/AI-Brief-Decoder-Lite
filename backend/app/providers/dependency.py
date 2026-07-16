from typing import Annotated

from fastapi import Depends

from app.config import Settings, get_settings
from app.providers.base import LLMProvider
from app.providers.factory import get_provider


def get_llm_provider(settings: Annotated[Settings, Depends(get_settings)]) -> LLMProvider:
    return get_provider(settings)


ProviderDep = Annotated[LLMProvider, Depends(get_llm_provider)]
