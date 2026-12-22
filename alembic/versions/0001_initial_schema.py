"""initial core schema"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0001"
down_revision: str | None = None
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "jobs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("state", sa.String(32), nullable=False),
        sa.Column("attempt_no", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("topic", sa.String(500), nullable=False),
        sa.Column("audience_need", sa.String(500), nullable=False),
        sa.Column("language", sa.String(32), nullable=False, server_default="fil"),
        sa.Column("idempotency_key", sa.String(128), nullable=True),
        sa.Column("error_category", sa.String(64), nullable=True),
        sa.Column("error_summary", sa.String(1000), nullable=True),
        sa.Column("cancel_reason", sa.String(1000), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("idempotency_key"),
    )
    op.create_index("ix_jobs_state_created", "jobs", ["state", "created_at"])

    op.create_table(
        "audit_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("job_id", sa.String(36), sa.ForeignKey("jobs.id"), nullable=False),
        sa.Column("actor", sa.String(128), nullable=True),
        sa.Column("action", sa.String(64), nullable=False),
        sa.Column("from_state", sa.String(32), nullable=True),
        sa.Column("to_state", sa.String(32), nullable=True),
        sa.Column("reason", sa.String(1000), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_audit_job_created", "audit_events", ["job_id", "created_at"])


def downgrade() -> None:
    op.drop_index("ix_audit_job_created", table_name="audit_events")
    op.drop_table("audit_events")
    op.drop_index("ix_jobs_state_created", table_name="jobs")
    op.drop_table("jobs")
