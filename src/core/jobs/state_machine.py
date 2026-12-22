from enum import StrEnum


class JobState(StrEnum):
    SUBMITTED = "submitted"
    VALIDATED = "validated"
    PLANNED = "planned"
    SCRIPTED = "scripted"
    CHECKED = "checked"
    VOICED = "voiced"
    RENDERED = "rendered"
    REVIEWED = "reviewed"
    QUEUED = "queued"
    PUBLISHED = "published"
    ANALYZED = "analyzed"
    FAILED = "failed"
    CANCELLED = "cancelled"


ALLOWED_TRANSITIONS: dict[JobState, frozenset[JobState]] = {
    JobState.SUBMITTED: frozenset({JobState.VALIDATED, JobState.FAILED, JobState.CANCELLED}),
    JobState.VALIDATED: frozenset({JobState.PLANNED, JobState.FAILED, JobState.CANCELLED}),
    JobState.PLANNED: frozenset({JobState.SCRIPTED, JobState.FAILED, JobState.CANCELLED}),
    JobState.SCRIPTED: frozenset({JobState.CHECKED, JobState.FAILED, JobState.CANCELLED}),
    JobState.CHECKED: frozenset(
        {JobState.VOICED, JobState.SCRIPTED, JobState.FAILED, JobState.CANCELLED}
    ),
    JobState.VOICED: frozenset({JobState.RENDERED, JobState.FAILED, JobState.CANCELLED}),
    JobState.RENDERED: frozenset({JobState.REVIEWED, JobState.FAILED, JobState.CANCELLED}),
    JobState.REVIEWED: frozenset(
        {JobState.QUEUED, JobState.SCRIPTED, JobState.FAILED, JobState.CANCELLED}
    ),
    JobState.QUEUED: frozenset({JobState.PUBLISHED, JobState.FAILED, JobState.CANCELLED}),
    JobState.PUBLISHED: frozenset({JobState.ANALYZED}),
    JobState.FAILED: frozenset({JobState.SUBMITTED, JobState.CANCELLED}),
    JobState.ANALYZED: frozenset(),
    JobState.CANCELLED: frozenset(),
}


class InvalidJobTransitionError(ValueError):
    pass


def transition_job(
    current: JobState,
    target: JobState,
    *,
    reason: str | None = None,
) -> JobState:
    if target not in ALLOWED_TRANSITIONS[current]:
        raise InvalidJobTransitionError(
            f"{current.value} -> {target.value} is not allowed" + (f": {reason}" if reason else "")
        )
    return target
