from enum import StrEnum


class FakeProviderMode(StrEnum):
    valid = "valid"
    malformed_json = "malformed_json"
    missing_fields = "missing_fields"
    invalid_severity = "invalid_severity"
    error = "error"
