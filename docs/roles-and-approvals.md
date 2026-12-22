# User Roles and Approvals

**Task:** T005 - Define User Roles and Approvals
**Source:** T002 MVP Scope, T003 Content Lifecycle, T004 Success Metrics
**Status:** Proposed for permission-matrix review
**Scope:** Local MVP, one project, no automatic publishing integration

## 1. Role model

May tatlong role sa MVP:

| Role | Accountability | Minimum access |
|---|---|---|
| **Admin** | Nag-configure ng MVP, user access, provider settings, at system safeguards. May pananagutan sa credentials, role assignment, at auditability. | System configuration at role management |
| **Operator** | Nagpapatakbo ng content job: nagsusubmit, nag-e-edit, nagre-render, nag-e-export, at kumukumpirma ng manual publication/analyzed records. | Assigned content jobs at job operations |
| **Reviewer** | Independiyenteng sumusuri sa script/checks at/o final package laban sa quality, accuracy, safety, at rights checklist. | Read and review assigned jobs |

Sa solo-creator MVP, puwedeng hawakan ng parehong tao ang `Operator` at `Reviewer` functions, ngunit dapat manatili ang separate approval action at recorded evidence. Hindi nito nire-relax ang admin requirement sa review of high-risk claims. Ang user label ay role, hindi legal authority o platform account owner.

Ang admin at reviewer ay hindi awtomatikong nagiging operator. Ang operator ay hindi awtomatikong may admin access.

## 2. Permission matrix

Legend: **Allow** = explicit permission; **Own** = may responsibility at access; **Gate** = puwedeng mag-record ng approval ngunit may required entry condition or second role; **No** = prohibited.

| Permission or action | Admin | Operator | Reviewer | Notes |
|---|---|---|---|---|
| Create or invite users | Allow | No | No | Isang account owner lang ang dapat maging admin. |
| Assign, change, or remove roles | Allow | No | No | Itala ang actor, target, old/new role, at timestamp. |
| Configure voice, template, provider, limits, or credentials | Allow | No | No | Reviewer/operator permission ay hindi nagbibigay ng secret access. |
| View audit logs and system settings | Allow | Own jobs only | Assigned jobs only | Admin may view all logs. |
| Submit a topic/job | No | Allow | No | Reviewer may suggest topics externally but cannot submit for the reviewer queue. |
| Edit topic, audience need, plan, or script draft | No | Allow | Propose changes only | Mga edit ng reviewer ay dapat ma-record at i-appruba/implements ng operator. |
| Run validation, planning, drafting, voice, or render | No | Allow | No | Tools may execute on behalf of the operator. |
| Supply or replace source notes | No | Allow | Allow in assigned review | Material sources and claims must remain verifiable. |
| Record or change an asset license/rights record | No | Allow | Propose only | Final rights ownership remains in operator review. |
| Approve `scripted -> checked` | No | No | Gate | Reviewer approval is required; operator may not self-approve when an independent reviewer is assigned. |
| Approve `checked -> voiced` | No | Gate | Allow | Human script/check approval belongs to the reviewer. The operator may approve only if no independent reviewer is available and records solo-review mode. |
| Approve `rendered -> reviewed` | No | Gate | Allow | Reviewer performs technical/editorial package review; operator resolves issues. |
| Approve `reviewed -> queued` | No | Gate | Allow only as reviewer | Final approval normally requires reviewer recommendation plus operator release. |
| Publish or upload publicly | No | No | No | No role may publish automatically in the MVP. |
| Record manual publication in `queued -> published` | No | Allow | No | Evidence must be operator-confirmed; reviewer is not required unless the content is high-risk and policy requires re-review. |
| Enter post-publication metrics in `published -> analyzed` | No | Allow | Allow in assigned review | Reviewer may enter/inspect metrics but cannot change publication records. |
| Retry a `failed` job | No | Allow | No | Reviewer cannot retry or alter failed processing. |
| Cancel any non-terminal job | No | Allow | No | Operator must record a reason. |
| Cancel `failed` or close terminal exception | No | Allow | No | Failed jobs may be closed/cancelled by the operator; no admin override. |
| Change lifecycle state outside allowed transitions | No | No | No | Admin cannot bypass lifecycle gates through role override. |
| Delete the job or audit trail | No | No | No | No role. |
| Update non-security project scope or metrics targets | No | Allow proposal | Allow proposal | Final scope/metric change requires project-owner approval recorded outside the job. |
| Change credentials, role rules, or spend limits | Allow | No | No | Admin action is configuration-only. |

## 3. Approval gates

### Gate A - Niche, topic, and plan

- **Entry:** Job is in `submitted`.
- **Approver:** Operator.
- **Required evidence:** Topic, audience need, niche fit, primary value, and basic value test.
- **Outcome:** `validated` or `planned`.
- **Rejected outcome:** Stay in `validated` for revision or move to `cancelled` with a reason.

The reviewer and admin do not need to approve ordinary MVP topics unless project policy separately marks the topic high-risk.

### Gate B - Script and claims

- **Entry:** Job is in `scripted`.
- **Approver:** Reviewer.
- **Required evidence:** Editable script, honest hook, one clear takeaway, material claim/source notes, and absence of unresolved high-risk claims.
- **Outcome:** `checked`.
- **Rejection:** Return to `scripted` with written corrections.

In single-person pilot operation, the operator may fill the reviewer role, but the action must be recorded as `solo_review=true` and the script/checklist must still be saved. This is not two-person approval; it is a pilot fallback, not the preferred control.

### Gate C - Voice and render readiness

- **Entry:** Voice/caption package is complete or render package is complete.
- **Approver:** Operator for operational readiness; Reviewer for package quality.
- **Required evidence:** Single approved voice, synchronized captions, successful export, no known rights issue, and final audio/visual inspection.
- **Outcome:** `voiced`, then `rendered`, then `reviewed`.
- **Rejection:** Use the earlier state: script/content issues go to `scripted`; asset, voice, caption, or render issues may use `voiced`/`rendered` and return to the responsible draft step.

### Gate D - Final content approval and queue

- **Entry:** Job is in `rendered` and the final review checklist is complete.
- **Primary approvers:** Reviewer confirms content quality; Operator records release approval.
- **Required evidence:** Accuracy/source status, rights/license, hook consistency, captions, audio, visuals, and MP4/export completeness.
- **Outcome:** `queued` only after both assigned approvals, or `solo_review=true` where the operator documented reviewer responsibility.
- **Rejection:** Return to `scripted` for content changes or `cancelled` if the job is stopped.

The operator may stop a job at any pre-publication state. No automatic public publishing permission exists.

### Gate E - Manual publication confirmation

- **Entry:** Job is in `queued`.
- **Permission:** Only the Operator may record that a manual post occurred.
- **Required evidence:** Platform name, publication date/time, and available public URL or equivalent operator-provided reference.
- **Outcome:** `published`.
- **Prohibited:** Recording `published` without operator-confirmed action outside the system, self-declared “ready” as proof of publication, or fabricated URLs.

No role can trigger an upload through this MVP.

### Gate F - Metrics and analysis

- **Entry:** Job is in `published`.
- **Permission:** Operator records metrics; Reviewer may enter or validate metrics on an assigned job.
- **Required evidence:** Platform, reporting window, data source, and `NULL` rather than zero for unavailable metrics.
- **Outcome:** `analyzed`.

## 4. Separation of duties

The preferred control model is:

- **Admin:** Trust and system configuration.
- **Reviewer:** Editorial and rights/quality judgment.
- **Operator:** Production and release execution.

For high-impact content, the topic must require additional human review, even in solo mode. The MVP excludes financial, medical, legal, and political advice from the default niche. Any exceptional topic in a sensitive area is not approved until the operator and assigned reviewer explicitly record the increased review and the unresolved claim status.

No one person may have two approval actions counted as independent approval in a team mode. In single-person pilot mode, solo review must remain visible and is not considered a second approver.

## 5. Retry and cancel rules

### Retry

- Only the Operator may retry a `failed` job.
- Retry is allowed only after the failure reason and fix are recorded.
- Failed artifacts and error history remain in place.
- The retry creates or increments an attempt number; it starts from `submitted` or another lifecycle-approved recovery state, never by forcing the job to `reviewed` or `published`.
- Admin may change provider configuration but cannot retry on behalf of the operator.
- Reviewer may request a new attempt but cannot execute it.

### Cancel

- Only the Operator may cancel an active job.
- The reason is required for every cancellation.
- Cancellation from `failed` is an operator decision to close the job.
- Cancellation is terminal. A new job is required for a later restart.
- Admin and Reviewer cannot cancel by role alone.

## 6. Audit record

Store at least these fields for role-sensitive and approval actions:

| Field | Purpose |
|---|---|
| `job_id`, `attempt_no` | Identify the content and retry attempt |
| `action` | Submit, edit, approve, reject, retry, cancel, publish confirmation, or metric entry |
| `from_state`, `to_state` | Provide lifecycle traceability |
| `actor_id`, `role` | Record who performed the action |
| `timestamp` | Record when the action occurred |
| `reason` | Required for reject, failure, retry, cancellation, and solo-review fallback |
| `artifact_ids` | Link script, source notes, voice, captions, render, review checklist, or export |
| `approval_type` | Script check, review, final release, or manual publication confirmation |
| `solo_review` | Mark when one person performed operator/reviewer duties |

The audit log must be append-only or otherwise protected from silent deletion or modification. No role may erase a prior approval or publication record.

## 7. MVP role restrictions

- There is no public-publisher role.
- There is no analytics-only role.
- There is no autonomous agent role with approval authority.
- There is no service account that may approve or publish content.
- Admin rights do not bypass content gates.
- Reviewer rights do not include manual publication confirmation or retry execution.
- Operator rights do not include credential/role configuration or silent bypass of reviewer gates.
