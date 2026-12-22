from dataclasses import dataclass
from datetime import UTC, datetime


@dataclass(frozen=True, slots=True)
class AuditRecord:
    action: str
    actor: str
    from_state: str | None
    to_state: str | None
    reason: str | None
    created_at: datetime


def audit_record(
    *,
    action: str,
    actor: str,
    from_state: str | None,
    to_state: str | None,
    reason: str | None = None,
) -> AuditRecord:
    return AuditRecord(
        action=action,
        actor=actor,
        from_state=from_state,
        to_state=to_state,
        reason=reason,
        created_at=datetime.now(UTC),
    )
