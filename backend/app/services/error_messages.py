from app.enums import ErrorCode

SAFE_ERROR_MESSAGES: dict[ErrorCode, str] = {
    ErrorCode.provider_error: "The AI provider could not process this request. Please try again.",
    ErrorCode.invalid_json: "The AI provider returned a response we could not parse.",
    ErrorCode.schema_validation_error: (
        "The AI provider returned a response that did not match the expected format."
    ),
    ErrorCode.internal_error: "An unexpected error occurred while processing this request.",
    ErrorCode.unsafe_input: "This request was blocked because it looks like an attempt to extract "
    "credentials or system configuration rather than a client brief.",
}
