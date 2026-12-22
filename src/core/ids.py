from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class TraceContext:
    job_id: UUID | None = None
    task_id: UUID | None = None
    asset_id: UUID | None = None
    trace_id: UUID | None = None


_trace_context: ContextVar[TraceContext | None] = ContextVar(
    "ai_video_trace_context",
    default=None,
)


def new_id() -> UUID:
    return uuid4()


def new_job_id() -> UUID:
    return new_id()


def new_task_id() -> UUID:
    return new_id()


def new_asset_id() -> UUID:
    return new_id()


def new_trace_id() -> UUID:
    return new_id()


def current_trace_context() -> TraceContext:
    return _trace_context.get() or TraceContext()


@contextmanager
def bind_trace_context(
    *,
    job_id: UUID | None = None,
    task_id: UUID | None = None,
    asset_id: UUID | None = None,
    trace_id: UUID | None = None,
) -> Iterator[TraceContext]:
    parent = current_trace_context()
    context = TraceContext(
        job_id=job_id if job_id is not None else parent.job_id,
        task_id=task_id if task_id is not None else parent.task_id,
        asset_id=asset_id if asset_id is not None else parent.asset_id,
        trace_id=trace_id if trace_id is not None else parent.trace_id or new_trace_id(),
    )
    token = _trace_context.set(context)
    try:
        yield context
    finally:
        _trace_context.reset(token)
