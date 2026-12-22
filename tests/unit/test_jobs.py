import pytest

from core.jobs.state_machine import (
    InvalidJobTransitionError,
    JobState,
    transition_job,
)


def test_documented_success_transition() -> None:
    assert transition_job(JobState.SUBMITTED, JobState.VALIDATED) is JobState.VALIDATED
    assert transition_job(JobState.QUEUED, JobState.PUBLISHED) is JobState.PUBLISHED
    assert transition_job(JobState.PUBLISHED, JobState.ANALYZED) is JobState.ANALYZED


def test_invalid_transition_is_rejected() -> None:
    with pytest.raises(InvalidJobTransitionError):
        transition_job(JobState.SUBMITTED, JobState.PUBLISHED)


def test_revision_and_retry_paths() -> None:
    assert transition_job(JobState.REVIEWED, JobState.SCRIPTED) is JobState.SCRIPTED
    assert transition_job(JobState.FAILED, JobState.SUBMITTED) is JobState.SUBMITTED
    assert transition_job(JobState.FAILED, JobState.CANCELLED) is JobState.CANCELLED
