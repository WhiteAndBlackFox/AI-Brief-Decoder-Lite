import random
import uuid

from app.enums import ErrorCode, RunStatus
from app.mock.base import MockFactory
from app.mock.error_messages import ERROR_MESSAGES
from app.mock.faker import fake
from app.mock.structured_result import build_mock_structured_result
from app.models import DecodeRun

_SUCCESS_RATE = 0.7


class DecodeRunMockFactory(MockFactory[DecodeRun]):
    def build_one(self) -> DecodeRun:
        if random.random() < _SUCCESS_RATE:
            return self._build_succeeded()
        return self._build_failed()

    def _build_succeeded(self) -> DecodeRun:
        structured_result = build_mock_structured_result()
        return DecodeRun(
            id=uuid.uuid4(),
            status=RunStatus.succeeded,
            input_text=fake.paragraph(nb_sentences=5),
            structured_result=structured_result,
            raw_provider_output=str(structured_result),
        )

    def _build_failed(self) -> DecodeRun:
        error_code = random.choice(list(ErrorCode))
        return DecodeRun(
            id=uuid.uuid4(),
            status=RunStatus.failed,
            input_text=fake.paragraph(nb_sentences=5),
            structured_result=None,
            raw_provider_output=fake.text(max_nb_chars=120),
            error_code=error_code,
            error_message=ERROR_MESSAGES[error_code],
        )
