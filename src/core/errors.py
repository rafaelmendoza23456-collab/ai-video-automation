from enum import StrEnum

from pydantic import ValidationError as PydanticValidationError

from providers.exceptions import (
    ProviderConfigurationError,
    ProviderError,
    ProviderUnavailableError,
)


class ErrorCategory(StrEnum):
    VALIDATION = "validation"
    PROVIDER_TRANSIENT = "provider_transient"
    PROVIDER_PERMANENT = "provider_permanent"
    QUOTA = "quota"
    POLICY = "policy"
    TIMEOUT = "timeout"
    INTERNAL = "internal"


class PipelineError(Exception):
    def __init__(
        self,
        message: str,
        *,
        category: ErrorCategory,
        retryable: bool = False,
    ) -> None:
        super().__init__(message)
        self.category = category
        self.retryable = retryable


class ValidationError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.VALIDATION)


class ProviderTransientError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.PROVIDER_TRANSIENT, retryable=True)


class ProviderPermanentError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.PROVIDER_PERMANENT)


class QuotaExceededError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.QUOTA)


class PolicyViolationError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.POLICY)


class PipelineTimeoutError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.TIMEOUT, retryable=True)


class InternalPipelineError(PipelineError):
    def __init__(self, message: str) -> None:
        super().__init__(message, category=ErrorCategory.INTERNAL)


def classify_exception(error: Exception) -> PipelineError:
    if isinstance(error, PipelineError):
        return error
    if isinstance(error, PydanticValidationError):
        return ValidationError("Input validation failed")
    if isinstance(error, TimeoutError):
        return PipelineTimeoutError("Operation timed out")
    if isinstance(error, ProviderUnavailableError):
        return ProviderTransientError("Provider is temporarily unavailable")
    if isinstance(error, ProviderConfigurationError):
        return ProviderPermanentError("Provider configuration is invalid")
    if isinstance(error, ProviderError):
        return ProviderPermanentError("Provider operation failed")
    return InternalPipelineError("Unexpected internal error")
