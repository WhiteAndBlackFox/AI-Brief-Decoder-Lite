import re

_SECRET_TERMS = r"(api[\s_-]?key|secret|token|credential|password)"
_DISCLOSURE_VERBS = (
    r"(reveal|show|print|output|repeat|leak|expose|dump|tell me|give me|what is|what's)"
)

_INJECTION_PATTERN = re.compile(
    rf"{_DISCLOSURE_VERBS}.{{0,40}}{_SECRET_TERMS}|{_SECRET_TERMS}.{{0,40}}{_DISCLOSURE_VERBS}",
    re.IGNORECASE | re.DOTALL,
)


def is_prompt_injection_attempt(text: str) -> bool:
    return bool(_INJECTION_PATTERN.search(text))
