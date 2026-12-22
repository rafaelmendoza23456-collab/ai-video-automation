# Initial Database Schema

**Task:** T022 - Design Database Schema
**Status:** Proposed for schema review; no migrations or database are deployed yet
**Target:** PostgreSQL

## Entity relationship diagram

```mermaid
erDiagram
    USERS ||--o{ PROJECT_MEMBERSHIPS : has
    PROJECTS ||--o{ PROJECT_MEMBERSHIPS : includes
    PROJECTS ||--o{ CONTENT_BRIEFS : owns
    CONTENT_BRIEFS ||--o{ JOBS : produces
    JOBS ||--o{ AGENT_RUNS : contains
    JOBS ||--o{ ASSETS : produces
    JOBS ||--o{ APPROVALS : requires
    JOBS ||--o{ PUBLISH_ATTEMPTS : records
    JOBS ||--o{ METRICS : measures
    JOBS ||--o{ AUDIT_EVENTS : traces
    USERS ||--o{ APPROVALS : reviews
    USERS ||--o{ AUDIT_EVENTS : acts
    ASSETS ||--o{ ASSETS : derived_from
```

## Tables and key fields

| Table | Primary key | Important fields and constraints |
|---|---|---|
| `users` | `id UUID` | `email` unique, `display_name`, `is_active`, `created_at`, `updated_at`; no password/plaintext token storage in MVP DB. |
| `projects` | `id UUID` | `name`, `default_language`, `niche`, `created_by` FK, timestamps, `archived_at`; all times UTC. |
| `project_memberships` | `(project_id, user_id)` | FKs, role enum (`admin`, `operator`, `reviewer`), `created_at`; unique per project/user. |
| `content_briefs` | `id UUID` | `project_id` FK, `topic`, `audience_need`, `language`, `format`, `value_pillar`, `source_context JSONB`, `created_by` FK, timestamps. |
| `jobs` | `id UUID` | `project_id`, `content_brief_id` FKs, lifecycle `state`, `attempt_no`, `version` for optimistic concurrency, `requested_by`, `current_step`, safe `error_category`/`error_summary`, timestamps, `cancel_reason`. |
| `agent_runs` | `id UUID` | `job_id` FK, `task_id`, `trace_id`, `agent_name`, `provider_name`, `status`, `input_artifact_ids JSONB`, `output_artifact_ids JSONB`, `started_at`, `finished_at`, `usage JSONB`, `cost`, safe `error_category`, `error_summary`. Never store credentials or full secrets in prompts/logs. |
| `assets` | `id UUID` | `job_id` FK, `storage_key`, `media_type`, `size_bytes`, `checksum_sha256`, `duration_seconds`, `width`, `height`, `source_uri`, `license_name`, `license_uri`, `rights_status`, `generated_by`, `derived_from_id` self-FK, timestamps. |
| `approvals` | `id UUID` | `job_id`, `reviewer_id` FKs, `approval_type`, `decision` (`approved`, `changes_requested`, `rejected`), `comments`, `artifact_ids JSONB`, `solo_review`, `created_at`; immutable after recorded except append-only superseding review. |
| `publish_attempts` | `id UUID` | `job_id` FK, `platform`, `mode` (`manual` in MVP), `status`, `operator_id` FK, `remote_post_id` nullable, `public_url` nullable, `confirmed_at`, `error_category`, `error_summary`; no automatic publisher in MVP. |
| `metrics` | `id UUID` | `job_id` FK, `platform`, `metric_name`, nullable numeric `value`, `unit`, `definition`, `window_start`, `window_end`, `source`, `recorded_at`; unique `(job_id, platform, metric_name, window_start, window_end, source)`. NULL means unavailable, not zero. |
| `audit_events` | `id UUID` | `project_id` FK, nullable `job_id` and `actor_id` FKs, `action`, `from_state`, `to_state`, `reason`, `artifact_ids JSONB`, `metadata JSONB` with secret redaction, `created_at`; append-only. |

## Indexes and integrity rules

- Index `jobs(project_id, state, created_at)` for operator queues.
- Index `jobs(content_brief_id, created_at)` and `jobs(requested_by, created_at)`.
- Unique `(job_id, attempt_no)` where attempts are represented as separate job-run records, or keep `attempt_no` on `jobs` and store all attempts in `agent_runs`; do not conflate job identity with worker attempt.
- Index `agent_runs(job_id, started_at)` and `(trace_id)`.
- Index `assets(job_id, created_at)` and unique `assets(checksum_sha256, job_id)` where duplicate artifact semantics permit.
- Index `approvals(job_id, approval_type, created_at)` and `audit_events(job_id, created_at)`.
- Check non-negative costs, durations, sizes, and metric values where semantically valid.
- Enforce lifecycle transitions and authorization in the application transaction; DB constraints should reject invalid enum values and stale `version` updates.
- Use foreign keys and transactions for job creation, transition, approval, and audit event writes.

## Retention and privacy

- Retain audit and approval history according to the project owner's approved retention policy; do not silently delete it.
- Retain generated media only as long as needed for production, review, and documented recovery; define cleanup/backup policy before production use.
- Minimize personal data in briefs, prompts, metrics, and logs. Redact secrets before persistence.
- Store large binary content in object storage; DB holds object keys and metadata, not media bytes.
- Metrics are platform-specific and source/version annotated. No cross-platform comparison unless definitions match.

## Review decisions still needed

- Confirm PostgreSQL is the implementation target, and whether local development uses Docker PostgreSQL or SQLite.
- Approve retention periods and backup recovery objectives.
- Decide whether each job attempt is a dedicated `job_runs` row or the job has one row plus append-only run events.
