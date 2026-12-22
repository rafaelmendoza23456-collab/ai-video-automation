# MVP Risk Register

**Task:** T008 - Create Risk Register
**Source:** T002 MVP Scope, T003 Lifecycle, T006 Architecture
**Status:** Proposed for risk review
**Review cadence:** Weekly during pilot; update immediately after a material incident

## 1. Rating method

| Rating | Likelihood | Impact |
|---|---|---|
| Low | Unlikely in the pilot or historically rare | Limited to one attempt/artifact, no public harm |
| Medium | Possible during normal MVP use or provider changes | Rework, cost increase, delay, or localized quality/rights issue |
| High | Likely during pilot or could occur repeatedly | Published misinformation, rights violation, credential exposure, significant outage, or account/data loss |

**Priority:** Red for High/High, High/Medium, or Medium/High; Amber for Medium/Medium or Low/High; Green for Low/Low or Low/Medium.

Risk likelihood and impact must be re-scored after an incident or provider/control change. Residual rating is assessed after the listed mitigations are active.

## 2. Risk register

| ID | Risk | Likelihood | Impact | Priority | Indicators / trigger | Prevention and mitigation | Owner | Residual rating | Response / escalation |
|---|---|---:|---:|---|---|---|---|---|---|
| R1 | **API access failure or unauthorized access** | Medium | High | Red | 401/403, token expiration, unexpected role, or provider access from unknown process | Use least-privilege credentials; enforce RBAC in the API/state machine; rotate keys; keep platform adapters disabled; alert on unexpected 401/403; review audit logs | Admin; Operator for job access | Low/Medium | Quarantine credentials/process, revoke/rotate exposed key, verify role assignment, and move job to `failed` or keep it at the last verified state. |
| R2 | **Copyright or asset license violation** | Medium | High | Red | Missing provenance/license, incompatible terms, known third-party media, or unclear music/visual rights | Use only original, public-domain, or permitted assets; require source/license metadata and checksum; block render/review approval for unknown rights; preserve provenance in export package | Reviewer and Operator | Low/High | Remove asset, return job to `scripted`/`rendered` as appropriate, or cancel; do not publish. |
| R3 | **Hallucinated facts or unsupported claims** | High | High | Red | Fabricated source, unsupported statistic/quotation, unsupported certainty, or unresolved claim note | Treat provider output as draft; source tracking; claim/source review; block scripts with unresolved material/high-risk claims; independent human review before approval | Reviewer (accountable); Operator remediates | Medium/Medium | Return to `scripted`, correct/source the claim or remove it, rerun downstream checks, and document correction. |
| R4 | **Prompt injection through external text or assets** | Medium | High | Red | Retrieved text instructs tools, provider, or state machine; hidden instructions, links, or mismatched output | Treat external content as untrusted; no tool permissions derived from retrieved text; keep provider content in draft; enforce allow-listed worker actions and server-side lifecycle transitions | Admin; Operator validates inputs | Low/Medium | Quarantine affected draft/artifacts, stop downstream steps, inspect provider and source logs, and restart only after sanitization. |
| R5 | **Token, credential, or secret leak** | Medium | High | Red | Secret appears in source, prompts, logs, exports, screenshots, or test fixtures | OS secret store/environment config; scrub logs and export package; least privilege; secret scanning before commit/release; rotate on exposure | Admin | Low/High | Revoke and rotate immediately; review logs and Git history; remove secret from source/export; notify the project owner and assess affected provider accounts. |
| R6 | **Cost spike or budget overruns** | Medium | Medium | Amber | Unexpected usage, repeated retries, paid-provider rate increase, or cost higher than baseline | Paid providers remain optional; usage caps, quotas, timeouts, bounded retries, per-job cost logging, and no automatic paid fallback | Admin (limits); Operator (approval) | Low/Medium | Pause paid provider, cancel or switch to manual/mock/free workflow, and review attempts/cost before resuming. |
| R7 | **Provider/API downtime or degraded quality** | Medium | Medium | Amber | Timeouts, elevated error rate, missing output, provider rate limit, or unusable draft | Provider abstraction/adapters; bounded retries; manual fallback; fixed sample inputs; provider health and response validation | Operator; Admin for provider configuration | Low/Medium | Mark attempt `failed`, preserve partial artifacts, and allow manual editing or provider switch; retry only after transient issue is resolved. |
| R8 | **Platform account restriction or policy violation** | Low | High | Amber | Platform warning/removal, API restriction, account feature loss, or manual post rejection | MVP does no automatic publishing; follow official policies; manual posting; no unauthorized scraping; platform adapters remain disabled; one platform-neutral master export | Operator; Project Owner | Low/Medium | Stop posting, preserve export package, review account notice/platform rules, and cancel or hold affected jobs. |
| R9 | **Data loss or corrupted artifacts** | Medium | High | Red | Missing DB row, missing MP4, storage mismatch, failed backup, or checksum mismatch | Durable local queue, relational DB, local storage backups, checksums, retained source/license/approval artifacts, immutable audit history | Admin; Operator maintains recovery copies | Low/High | Stop writes, preserve available files/logs, restore from verified backup, revalidate package/checksum, and record incident/recovery. |
| R10 | **Misleading hook or mismatch between hook and content** | Medium | Medium | Amber | Hook promise differs from script/video, missing takeaway, or sensational language | Honest-hook rule; required hook/content check; reviewer gate before `voiced` and `queued`; operator edits and reruns review | Reviewer | Low/Medium | Return to `scripted`, revise hook or content, and rerun fact/check and downstream approval. |
| R11 | **High-impact or unsafe content beyond MVP niche** | Medium | High | Red | Financial/medical/legal/political claim, harmful claim, private-person data, or dangerous instruction | Exclude high-impact topics from default niche; flag sensitive topics; require explicit human review and do not approve unresolved safety impact | Reviewer; Operator | Low/High | Stop/cancel the job or move to revision; obtain appropriate subject-matter review outside MVP before any publication. |
| R12 | **Workflow state bypass or invalid approval** | Low | High | Amber | Direct worker/API state change, missing approver evidence, retry to published state, or audit gap | Enforce server-side lifecycle transitions and RBAC; append-only audit; no provider or worker approval authority; validate required artifacts/roles | Admin; Orchestrator/API owner | Low/High | Keep or revert to last verified state, invalidate the record, investigate logs/configuration, and require valid re-approval. |
| R13 | **Poor or inaccessible video quality** | Medium | Medium | Amber | Broken captions, wrong 9:16 format, missing audio, unreadable text, or failed render checksum | Fixed template; format/audio/caption checks; render checksum and manual package review; export no false success | Operator; Reviewer | Low/Medium | Return to `voiced` or `rendered`, reprocess, rerun final review, and do not move to `queued`. |
| R14 | **Unauthorized scraping or data collection** | Low | High | Amber | Request to use unauthorized content, scraping logs, or data source without terms/permission | No scraping in MVP; use operator-provided/authorized sources; source and license records; platform adapters disabled | Operator; Admin | Low/Medium | Stop collection, delete unauthorized data, document the source issue, and cancel/revise the job if necessary. |

## 3. Risk acceptance

- **Owner** means the person accountable for action and closure, not necessarily the person who executes every mitigation.
- A risk is **open** until its mitigation and residual rating are recorded.
- A risk above the residual threshold cannot be accepted silently. The Project Owner must document the exception, scope, expiry date, and monitoring plan.
- Financial/medical/legal/political and other high-impact topics remain outside the default MVP niche. High-impact exceptions require additional subject-matter review before publication.
- Published performance is not a reason to override safety, accuracy, rights, or account-policy risks.

## 4. Incident and failure response

1. Stop or isolate the affected job/provider/account before further output or publication.
2. Preserve timestamps, logs, source notes, artifacts, provider usage, and relevant audit entries.
3. Move the job according to T003: `failed` for technical failure, `cancelled` for intentional close, or earlier success state for content revision.
4. Assign an owner and record the cause, affected assets/accounts, containment, recovery, and residual risk.
5. Revoke or rotate credentials, remove unauthorized data/assets, or restore backups when applicable.
6. Add a follow-up mitigation and re-score the risk before future retries.

## 5. Risk controls by architecture boundary

| Boundary | Key risks | Controls |
|---|---|---|
| TB1 - Human/browser | Unauthorized actions, invalid approval, misleading UI state | API-side authentication/RBAC, T005 approval gates, lifecycle validation, audit log |
| TB2 - Local app/workstation | Secret exposure, data loss, state bypass, queue/render failure | Protected credentials, backups, checksums, append-only audit, worker least privilege |
| TB3 - External providers/assets | Hallucination, prompt injection, copyright, outage, cost/cost spike | Untrusted input/output, source checks, provider abstraction, limits, bounded retries, manual fallback |
| TB4 - Platforms | Account restriction, unauthorized publication/data collection | Draft-only MVP, disabled adapters, manual posting, official policies, no scraping |

## 6. Initial pilot watchlist

The first 3–5 end-to-end test videos should record:

- Provider/API failures and recovery time.
- Rework caused by script, fact-check, voice, caption, or render defects.
- Direct cost and retries.
- Missing or unclear asset rights.
- Approval bypass or audit gaps.
- Any token/credential leak, unsafe claim, misleading hook, or publication-policy warning.

These events update likelihood or impact before the pilot is expanded.
