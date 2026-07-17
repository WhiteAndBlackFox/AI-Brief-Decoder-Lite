from enum import StrEnum


class ProviderName(StrEnum):
    fake = "fake"
    anthropic = "anthropic"
    openai = "openai"
    custom = "custom"
