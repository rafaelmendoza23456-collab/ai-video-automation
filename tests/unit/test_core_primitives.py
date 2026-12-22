import json
import logging
from uuid import UUID

import pytest
from pydantic import ValidationError as PydanticValidationError

from core.config import Environment, Settings
from core.errors import (
    ErrorCategory,
    PipelineTimeoutError,
    PolicyViolationError,
    ProviderTransientError,
    QuotaExceededError,
    ValidationError,
    classify_exception,
)
from core.ids import (
    bind_trace_context,
    current_trace_context,
    new_asset_id,
    new_job_id,
    new_task_id,
    new_trace_id,
)
from core.logging import JsonLogFormatter, redact


def test_generated_ids_are_uuid_and_distinct() -> None:
    ids = {new_job_id(), new_task_id(), new_asset_id(), new_trace_id()}
    assert len(ids) == 4
    assert all(isinstance(value, UUID) for value in ids)


def test_trace_context_propagates_and_resets() -> None:
    job_id = new_job_id()
    task_id = new_task_id()
    assert current_trace_context().job_id is None

    with bind_trace_context(job_id=job_id) as parent:
        assert parent.job_id == job_id
        assert parent.trace_id is not None
        with bind_trace_context(task_id=task_id) as child:
            assert child.job_id == job_id
            assert child.task_id == task_id
            assert child.trace_id == parent.trace_id
        assert current_trace_context() == parent

    assert current_trace_context().job_id is None


def test_error_taxonomy_exposes_retry_policy() -> None:
    assert ProviderTransientError("busy").retryable
    assert PipelineTimeoutError("timeout").retryable
    assert not ValidationError("bad input").retryable
    assert not QuotaExceededError("quota").retryable
    assert not PolicyViolationError("blocked").retryable
    assert ProviderTransientError("busy").category == ErrorCategory.PROVIDER_TRANSIENT
    assert classify_exception(TimeoutError()).retryable
    assert classify_exception(ValueError()).category == ErrorCategory.INTERNAL


def test_settings_are_typed_and_external_credentials_fail_fast() -> None:
    settings = Settings(
        environment=Environment.TEST,
        llm_provider="mock",
        require_external_credentials=True,
    )
    assert settings.environment is Environment.TEST
    assert settings.max_retries == 2

    with pytest.raises(PydanticValidationError, match="AI_VIDEO_LLM_API_KEY"):
        Settings(
            llm_provider="external",
            require_external_credentials=True,
        )


def test_log_formatter_emits_trace_fields_and_redacts_secrets() -> None:
    record = logging.LogRecord(
        name="pipeline",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="provider request",
        args=(),
        exc_info=None,
    )
    record.agent = "script"
    record.event = "provider_call"
    with bind_trace_context(job_id=new_job_id(), trace_id=new_trace_id()):
        output = JsonLogFormatter("test-service").format(record)
    payload = json.loads(output)
    assert payload["service"] == "test-service"
    assert payload["agent"] == "script"
    assert payload["job_id"]
    assert payload["trace_id"]
    assert redact({"api_key": "do-not-log"})["api_key"] == "[REDACTED]"
    assert "secret-value" not in redact("Authorization: Bearer secret-value")
