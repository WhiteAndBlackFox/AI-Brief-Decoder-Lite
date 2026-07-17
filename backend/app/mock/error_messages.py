from app.enums import ErrorCode

ERROR_MESSAGES: dict[ErrorCode, str] = {
    ErrorCode.provider_error: "The LLM provider request failed.",
    ErrorCode.invalid_json: "Provider response was not valid JSON.",
    ErrorCode.schema_validation_error: "Provider response did not match the expected schema.",
    ErrorCode.internal_error: "Unexpected internal error while decoding the brief.",
    ErrorCode.unsafe_input: "Blocked: input looked like a credential-disclosure attempt.",
}
