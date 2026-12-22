# MVP Architecture

**Task:** T006 - Create Architecture Diagram
**Source:** T002 MVP Scope, T003 Content Lifecycle, T004 Metrics, T005 Roles
**Status:** Proposed for architecture walkthrough
**Deployment:** Single Windows workstation for the local MVP

## 1. Architecture goal

Ang MVP ay isang local-first, modular content-production pipeline para sa isang operator at isang optional reviewer. Gumagawa ito ng review-ready 9:16 video at draft-only supporting package; hindi ito direktang nagpu-publish sa social platforms.

Ang architecture ay modular upang mapalitan ang AI provider o worker nang hindi binabago ang lifecycle, ngunit hindi nangangailangan ng microservices sa unang release. Isang API/application process ay puwedeng tumakbo sa workstation, kasama ang mga worker na processes o async tasks sa likod ng local queue.

## 2. System diagram

```mermaid
flowchart TB
    subgraph TB1["Trust boundary: human / browser"]
        Dashboard["Dashboard<br/>job status, review, approval"]
        Admin["Admin"]
        Operator["Operator"]
        Reviewer["Reviewer"]
    end

    subgraph TB2["Trust boundary: local MVP application"]
        API["API / application service<br/>authentication, validation, RBAC"]
        Orchestrator["Orchestrator / state machine<br/>T003 lifecycle transitions"]
        Queue["Queue<br/>local in-process or durable local queue"]

        subgraph Workers["Workers"]
            ScriptWorker["Script / planning worker"]
            CheckWorker["Fact-check / source worker"]
            VoiceWorker["Voice / caption worker"]
            RenderWorker["Video assembly / render worker"]
            ExportWorker["Metadata / export worker"]
        end

        DB["Relational DB<br/>jobs, users, approvals, metrics, audit"]
        Storage["Object storage / local filesystem<br/>scripts, audio, assets, captions, videos"]
        Secrets["Secret store / environment config<br/>provider credentials"]
    end

    subgraph TB3["Trust boundary: external services"]
        TextProvider["External text / AI provider<br/>optional"]
        VoiceProvider["External voice / TTS provider<br/>optional"]
        AssetSources["Licensed asset sources<br/>manual or adapter"]
    end

    subgraph TB4["Trust boundary: platform accounts"]
        PlatformAdapters["Platform adapters<br/>disabled for MVP"]
        Platforms["YouTube Shorts / Reels / TikTok / Instagram"]
    end

    Admin -->|"RBAC: configure"| API
    Operator -->|"submit, edit, run, retry, cancel"| Dashboard
    Reviewer -->|"review, approve, reject"| Dashboard
    Dashboard -->|"HTTPS/local RPC"| API

    API -->|"authenticated command"| Orchestrator
    Orchestrator -->|"create/update job and transition"| DB
    Orchestrator -->|"enqueue step"| Queue
    Queue -->|"job step"| ScriptWorker
    Queue -->|"job step"| CheckWorker
    Queue -->|"job step"| VoiceWorker
    Queue -->|"job step"| RenderWorker
    Queue -->|"job step"| ExportWorker

    ScriptWorker --> TextProvider
    CheckWorker -->|"retrieval; untrusted content"| AssetSources
    VoiceWorker --> VoiceProvider
    VoiceWorker --> AssetSources
    RenderWorker --> Storage
    ExportWorker --> Storage

    TextProvider -->|"untrusted draft"| ScriptWorker
    VoiceProvider -->|"audio or error"| VoiceWorker
    AssetSources -->|"licensed asset metadata/file"| Storage

    ScriptWorker -->|"draft artifacts"| Storage
    CheckWorker -->|"source notes and claim findings"| Storage
    VoiceWorker -->|"audio and captions"| Storage
    RenderWorker -->|"MP4"| Storage
    ExportWorker -->|"review package"| Storage

    Storage -->|"artifact download"| Dashboard
    DB -->|"job and metrics data"| Dashboard
    Orchestrator -->|"status and failures"| DB
    Secrets -.->|"credentials"| API
    Secrets -.->|"credentials"| Workers

    Operator -->|"manual posting outside system"| Platforms
    PlatformAdapters -.->|"disabled / future integration"| Platforms
    Operator -.->|"optional authorized metrics entry"| API

    ScriptWorker -->|"success/error"| Orchestrator
    CheckWorker -->|"success/error"| Orchestrator
    VoiceWorker -->|"success/error"| Orchestrator
    RenderWorker -->|"success/error"| Orchestrator
    ExportWorker -->|"success/error"| Orchestrator

    Orchestrator -->|"failed/cancelled; retry/cancel"| Dashboard
```

## 3. Component responsibilities

| Component | MVP responsibility | Data stored or passed |
|---|---|---|
| Dashboard | Operator/reviewer/admin interface; submit topic, view status, review artifacts, approve, retry, or cancel jobs. | User actions, review evidence, audit requests |
| API/application service | Authentication, RBAC, input validation, approval checks, audit writes, and lifecycle command validation. | Job commands and authorization context |
| Orchestrator/state machine | Enforce T003 transitions and required entry conditions; dispatch steps; combine worker results. | State, attempt number, timestamps, artifact references |
| Queue | Sequence worker tasks and retain pending jobs. The MVP may use an in-process queue or durable local queue. | Job ID, attempt number, step, retry metadata |
| Script/planning worker | Build or edit idea, outline, and Filipino/Taglish script. | Prompt/input and editable draft; provider cost |
| Fact-check/source worker | Record claim findings and source notes; flag uncertain or high-risk claims. | Source URLs, excerpts/notes, claim status |
| Voice/caption worker | Generate or accept manual narration, and synchronize captions. | Voice preset, audio, transcript, SRT/captions |
| Render worker | Assemble approved/licensed assets and produce the 9:16 MP4. | Timeline, MP4, render logs |
| Export worker | Create metadata drafts and package script, audio, captions, source notes, checklist, and video. | Export manifest and package |
| Relational DB | Persist users, roles, jobs, lifecycle transitions, approvals, audit records, metrics, and cost. | Structured records |
| Object/local storage | Store generated and uploaded assets, intermediate files, and review package. | Binary/text artifacts and checksums |
| External AI providers | Optional text and voice generation. Provider loss or cost limits must not pretend to be success. | Provider inputs/outputs and usage |
| Licensed asset sources | Supply permitted visuals, music, or references. | Source and license metadata |
| Platform adapters | Disabled adapter interface reserved for future, authorized integrations. | No active publish or analytics dependency |

## 4. Trust boundaries

### TB1 - Human/browser

- I-authenticate ang users at i-enforce ang T005 RBAC sa API, hindi sa dashboard UI lamang.
- Ihiwalay ang Admin, Operator, at Reviewer actions.
- Treat browser input as untrusted; server-side validation is required.
- Walang public publish control sa MVP.

### TB2 - Local application and workstation

- Secrets ay nasa OS secret store, environment configuration, o protected credential file; hindi sa source code, prompts, logs, o database fields.
- Workers may receive only the job data and credentials needed for their step.
- DB and storage should require write permissions for the local application; reviewers and operators should not receive direct database-secret access.
- Store source/license metadata and checksums with each artifact.

### TB3 - External AI/asset providers

- Treat provider outputs and external text as untrusted content.
- External content cannot directly change lifecycle state or approval records.
- Validate provider availability, quotas, response size, and timeout.
- No provider may publish content or approve a job.
- Provider output is draft until human check.

### TB4 - Platform APIs and accounts

- Draft-only MVP: platform adapters are not deployed or enabled.
- Publishing and metrics remain manual unless a later architecture review authorizes and configures official APIs.
- No credentials or platform data are required to complete the core MVP workflow.

## 5. Data flow

1. The Operator submits topic and audience context through the Dashboard.
2. API validates the request and the Orchestrator records `submitted`.
3. The Orchestrator enqueues planning and validation. Provider results are stored as drafts, not as approved facts.
4. The Fact-check worker produces source notes and claim flags. Reviewer approval moves the lifecycle toward `checked`.
5. The approved script goes to the Voice/caption worker. Unresolved high-risk claims stop the flow.
6. The Render worker reads approved script, assets, and license records, then writes audio/captions/MP4 to Storage.
7. Export worker creates metadata drafts and the review manifest.
8. Reviewer and Operator perform Gate D approvals. Only then can the job become `queued`.
9. The Operator manually posts outside the system and may record the publication in the Dashboard. The system marks only the confirmed record as `published`.
10. Authorized metrics may be manually entered for `analyzed`; the system keeps the platform and reporting window.

## 6. Failure paths

| Failure | Detection | Required response | Allowed next state |
|---|---|---|---|
| Invalid topic, missing audience need, or outside niche | API/Orchestrator validation | Reject clearly; retain input; no generated output marked approved | Stay `submitted`/`validated`, or `cancelled` |
| Provider timeout or unavailable | Worker timeout/health check | Mark attempt failed; preserve partial artifacts; surface provider and quota/timeout error | `failed`; Operator may cancel or retry |
| Provider hallucination or unsupported claim | Fact/source review | Keep claim unresolved; block script/check approval; do not publish | `scripted`/`checked` or `failed` |
| Asset rights unknown or license incompatible | Asset/license validation | Do not render or approve; record missing license | `rendered`/`reviewed` or `failed` |
| Voice/caption mismatch | Operator/reviewer check | Regenerate or supply narration manually; rerun captions | Return to `voiced`/`scripted` as needed |
| Render crash or export incomplete | Worker exit, timeout, output checksum/format check | Record error; keep prior approved artifact; no false success | `failed` |
| Database write failure | API/Orchestrator transaction error | Do not emit success or perform dependent step; log safely | `failed` or pause for operator |
| Storage upload/download failure | Worker checksum or object existence check | Retry bounded times; then fail the step and preserve logs | `failed` |
| Queue unavailable | Queue health check | Reject new processing with clear status; do not silently lose job | `submitted`/active state remains, or `failed` |
| Final review rejection | Reviewer/Operator action | Return for content revision or cancel | `scripted` or `cancelled` |
| Manual publication cannot be confirmed | Operator does not provide evidence | Keep in `queued`; never set `published` | `queued` or `cancelled` |

Workers should use bounded retries for transient errors, with attempt and backoff records. Permanent validation, rights, and approval failures do not retry automatically. The Operator may initiate a lifecycle-approved retry from `failed`; no provider or worker may bypass a human gate.

## 7. Delivery and availability boundaries

- The MVP runs while the Windows workstation is on. No cloud host is assumed.
- Durable queue and local storage are preferred over in-memory-only state; they must be recoverable after restart.
- The database and object storage should be backed up or reproducibly exported as a local package.
- The local queue age is a technical metric only. The lifecycle `queued` state means a review package is ready for manual posting, not that an internal worker is waiting.
- The MVP is intended for one creator. It may grow to multiple processes, but it does not need Kubernetes or multiple cloud services.

## 8. Explicit out-of-scope components

- No autonomous public publisher.
- No comment or DM service.
- No platform analytics ingestion service.
- No trend scraping or unauthorized platform data collection.
- No proprietary model training.
- No cloud multi-tenant control plane.
- No fully independent agent architecture.
- No complex dashboard or advanced analytics before the core workflow is stable.

## 9. Architecture completion criteria

The architecture is implementable when:

- Every lifecycle state has an API/state-machine owner and persisted audit record.
- Every approval in T005 is enforced at the API/orchestrator layer.
- Every worker reports success and explicit failure without bypassing the current lifecycle state.
- Any provider failure leaves a visible `failed` state and no false success.
- Storage paths include source, rights, script, audio, caption, render, and export artifacts.
- No platform adapter can publish or mark a job published before manual evidence is confirmed.
- A 3–5 video pilot can run locally with fixed sample inputs and no paid provider dependency.
