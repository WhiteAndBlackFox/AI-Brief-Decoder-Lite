from enum import StrEnum


class ErrorCode(StrEnum):
    provider_error = "provider_error"
    invalid_json = "invalid_json"
    schema_validation_error = "schema_validation_error"
    internal_error = "internal_error"
    unsafe_input = "unsafe_input"
