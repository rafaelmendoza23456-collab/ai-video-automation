# MVP Success Metrics

**Task:** T004 — Define Success Metrics
**Source:** Product Brief — AI Video Automation System; T002 MVP Scope; T003 Content Lifecycle
**Status:** Proposed operating targets for metrics review
**Review owner:** Project Owner / Operator

## 1. Measurement rules

- Provisional ang targets at thresholds sa ibaba. Magtatag muna ng baseline at repasuhin ang mga ito pagkatapos ng unang dalawang linggo ng pilot; hindi ito performance guarantee.
- Ihiwalay ang metrics ayon sa platform at reporting window. Huwag direktang ikumpara ang magkaibang platform kung magkaiba ang definitions nila.
- Mananatiling draft-only ang MVP. Hindi kailangan ang platform analytics API: maaaring manual na itala ang metrics mula sa awtorisadong platform export. Kung hindi pa nailalathala ang video o walang available na metric, itala itong `NULL`/not available, hindi zero.
- Iulat ang sample size kasama ng bawat rate. Ang maliit na bilang ng jobs o videos ay hindi sapat na batayan para baguhin ang strategy.
- Sukatin ang production completion hanggang sa ma-review ang export package. Hindi kailangang maging `published` ang job para maituring na matagumpay ang MVP production workflow.

## 2. Technical KPIs

| KPI | Formula / unit | Source | Cadence | Provisional target / threshold |
|---|---|---|---|---|
| Job success rate | `successful jobs ÷ started jobs × 100`; successful kung umabot sa `reviewed` o mas huling lifecycle state. | Job/lifecycle log; isang record kada job attempt. | Weekly, kasama ang bilang ng started jobs. | Target: ≥80% sa unang 3–5 end-to-end pilot videos, pagkatapos ay pagbutihin batay sa baseline. Threshold: <80% sa pilot, o anumang job na maling minarkahang successful, ay mangangailangan ng root-cause review. |
| Render time | `render completed_at − render_started_at`; seconds/minutes. Iulat ang median at p95 kung sapat ang sample. | Local render log at timestamps. | Kada render; weekly summary. | Target: itatag ang baseline sa unang 3–5 renders. Threshold: render na higit sa 2× ng pilot median ay iimbestigahan; huwag ipagpalagay na pare-pareho ang hardware/runtime. |
| Cost per completed video | `kabuuang direct generation at compute cost ÷ completed review packages`; project reporting currency/video. | Provider usage/cost records, compute/storage logs, at manual cost entries; i-normalize sa iisang reporting currency. | Kada video; monthly summary. | Target: walang kailangang paid service. Threshold: anumang hindi pa naaprubahang gastos, o paglagpas sa budget na itinakda ng operator bago gumamit ng paid service. |
| Failure rate | `failed jobs ÷ started jobs × 100`; cancelled jobs ay hindi failures ngunit kasama sa started denominator. | Job/lifecycle log at error records. | Weekly. | Target: walang unresolved failure na natatago o naiiwang walang owner. Threshold: anumang failure ay dapat may error/reason at triage; rate na >20% sa pilot ay nangangailangan ng root-cause review bago palawakin ang paggamit. |
| Processing queue age | `processing_started_at − processing_queued_at`; minutes/hours. Hindi ito oras na naghihintay ang draft package bago manual publishing. | Internal processing queue timestamps. | Weekly, isama ang pending jobs at kanilang kasalukuyang edad. | Target: ≤1 business day mula pagpasok sa processing queue. Threshold: >1 business day. Kung walang internal processing queue sa MVP, markahang N/A at huwag ipakahulugan ang lifecycle state `queued` bilang processing queue. |

Ang `successful jobs` ay jobs na umabot sa `reviewed`, `queued`, `published`, o `analyzed` sa T003 lifecycle. Dahil draft-only ang MVP, hindi required ang `published`. Ang `completed review package` ay may review-ready MP4 at supporting files; itinatala ang gastos kahit hindi matagumpay ang job upang hindi mawala ang cost ng rework.

## 3. Content KPIs

Kunin ang platform-defined value at definition kapag available; sa manual import, itala ang source, platform, video, at reporting window. Ang baseline ay per-platform at per-content format; gumamit ng hindi bababa sa limang comparable published videos bago magtakda ng performance baseline.

| KPI | Formula / unit | Source | Cadence | Provisional target / threshold |
|---|---|---|---|---|
| Views | Bilang ng views ayon sa platform definition, kada video at reporting window. | Awtorisadong platform analytics/export na mano-manong itinala; source ng platform ang kahulugan ng “view.” | 7 araw pagkatapos mag-post; weekly roll-up. | Target: itatag ang baseline ng unang 5 comparable posts sa bawat platform. Threshold: mas mababa sa 50% ng trailing 5-video median ay signal para mag-review, hindi awtomatikong pagkabigo. |
| Retention | Gamitin ang platform-provided average percentage viewed o completion rate. Kung average watch time lang ang available: `average watch time ÷ video duration × 100`; percent. | Platform analytics/export; itala kung aling retention definition ang ginamit. | 7 araw pagkatapos mag-post; weekly roll-up. | Target: mapanatili o mapabuti ang platform-specific baseline. Threshold: <80% ng trailing 5-video median; siyasatin ang hook, pacing, at value delivery. |
| Saves per 1,000 views | `saves ÷ views × 1,000`; saves/1,000 views. Kung views = 0 o unavailable, N/A. | Platform analytics/export. | 7 araw pagkatapos mag-post; weekly roll-up. | Target: mapanatili o mapabuti ang baseline. Threshold: <80% ng trailing 5-video median; suriin kung malinaw at kapaki-pakinabang ang takeaway. |
| Shares per 1,000 views | `shares ÷ views × 1,000`; shares/1,000 views. Kung views = 0 o unavailable, N/A. | Platform analytics/export. | 7 araw pagkatapos mag-post; weekly roll-up. | Target: mapanatili o mapabuti ang baseline. Threshold: <80% ng trailing 5-video median; suriin ang relevance/shareability nang hindi gumagamit ng engagement bait. |
| Click-through rate (CTR), kung available | `clicks ÷ impressions × 100`; percent. Gamitin lamang kung nagbibigay ang platform ng kaugnay na impression at click metrics at malinaw ang kanilang definitions. | Platform analytics/export para sa parehong video at reporting window; hindi kailangan sa platform-neutral draft. | 7 araw pagkatapos mag-post; weekly roll-up kung available. | Target: itatag at mapanatili/pagbutihin ang platform-specific baseline. Threshold: <80% ng trailing 5-video median kapag may sapat na comparable data. Kung hindi available o hindi angkop, N/A. |

Views lamang ay hindi sukatan ng content success. Gamitin ang retention, saves, shares, meaningful feedback, factual corrections, at editorial review para maunawaan kung nakatulong o nakaaliw ang video. Walang automatic strategy change batay sa isang video o iisang metric.

## 4. Review process

1. Itala ang job transitions, attempts, timestamps, failures, render duration, at direct cost habang ginagawa ang bawat video.
2. Pagkatapos ng bawat post, manu-manong magtala ng available na platform metrics sa iisang reporting window, bilang default 7 araw.
3. Sa weekly review, suriin ang technical KPIs, sample sizes, rework, at error reasons. Sa content review, ihambing lamang ang parehong platform at comparable formats.
4. Pagkatapos ng unang dalawang linggo, magtakda o mag-adjust ng baseline at thresholds. Idokumento ang dahilan ng pagbabago; huwag isakripisyo ang accuracy, rights, safety, o human approval para maabot ang target.

## 5. SQLite data model

Ang mga table na ito ay mungkahing local metrics log, hindi kinakailangang integration. Gumamit ng ISO-8601 UTC timestamps. Itala ang failed attempts; huwag i-overwrite ang mga ito sa retry. Ang `reporting_cost` ay dapat nasa iisang currency na pinili ng operator.

```sql
CREATE TABLE job_runs (
    job_id TEXT NOT NULL,
    attempt_no INTEGER NOT NULL CHECK (attempt_no > 0),
    status TEXT NOT NULL CHECK (status IN (
        'submitted', 'validated', 'planned', 'scripted', 'checked',
        'voiced', 'rendered', 'reviewed', 'queued', 'published',
        'analyzed', 'failed', 'cancelled'
    )),
    started_at TEXT NOT NULL,
    processing_queued_at TEXT,
    processing_started_at TEXT,
    render_started_at TEXT,
    render_completed_at TEXT,
    completed_at TEXT,
    reporting_cost REAL CHECK (reporting_cost IS NULL OR reporting_cost >= 0),
    error_reason TEXT,
    terminal_reason TEXT,
    PRIMARY KEY (job_id, attempt_no),
    CHECK (
        status != 'failed'
        OR error_reason IS NOT NULL
    ),
    CHECK (
        status != 'cancelled'
        OR terminal_reason IS NOT NULL
    )
);

CREATE TABLE content_metric_snapshots (
    content_id TEXT NOT NULL,
    platform TEXT NOT NULL,
    window_start TEXT NOT NULL,
    window_end TEXT NOT NULL,
    source TEXT NOT NULL,
    views INTEGER CHECK (views >= 0),
    impressions INTEGER CHECK (impressions >= 0),
    clicks INTEGER CHECK (clicks >= 0),
    average_watch_seconds REAL CHECK (average_watch_seconds >= 0),
    platform_retention_percent REAL CHECK (platform_retention_percent >= 0),
    saves INTEGER CHECK (saves >= 0),
    shares INTEGER CHECK (shares >= 0),
    video_duration_seconds REAL CHECK (video_duration_seconds > 0),
    recorded_at TEXT NOT NULL,
    notes TEXT,
    PRIMARY KEY (content_id, platform, window_start, window_end),
    CHECK (window_end >= window_start)
);
```

### Example technical KPI query

```sql
SELECT
    COUNT(*) AS started_jobs,
    SUM(CASE WHEN status IN (
        'reviewed', 'queued', 'published', 'analyzed'
    ) THEN 1 ELSE 0 END) AS successful_jobs,
    ROUND(
        100.0 * SUM(CASE WHEN status IN (
            'reviewed', 'queued', 'published', 'analyzed'
        ) THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS job_success_percent,
    SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) AS failed_jobs,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS failure_percent,
    ROUND(AVG(
        CASE WHEN render_completed_at IS NOT NULL
                   AND render_started_at IS NOT NULL
             THEN (julianday(render_completed_at)
                   - julianday(render_started_at)) * 86400.0
        END
    ), 1) AS average_render_seconds,
    ROUND(AVG(
        CASE WHEN processing_started_at IS NOT NULL
                   AND processing_queued_at IS NOT NULL
             THEN (julianday(processing_started_at)
                   - julianday(processing_queued_at)) * 24.0
        END
    ), 2) AS average_processing_queue_age_hours,
    ROUND(
        SUM(reporting_cost)
        / NULLIF(SUM(CASE WHEN status IN (
            'reviewed', 'queued', 'published', 'analyzed'
        ) THEN 1 ELSE 0 END), 0),
        2
    ) AS cost_per_successful_video,
    SUM(CASE WHEN reporting_cost IS NULL THEN 1 ELSE 0 END)
        AS jobs_missing_cost
FROM job_runs;
```

For jobs still waiting in an internal processing queue, calculate current age separately; this is not the lifecycle `queued` state for manual posting:

```sql
SELECT
    job_id,
    attempt_no,
    ROUND(
        (julianday(COALESCE(processing_started_at, 'now'))
         - julianday(processing_queued_at)) * 24.0,
        2
    ) AS processing_queue_age_hours,
    CASE WHEN processing_started_at IS NULL
         THEN 'waiting'
         ELSE 'started'
    END AS queue_status
FROM job_runs
WHERE processing_queued_at IS NOT NULL;
```

### Example content rate query

```sql
SELECT
    content_id,
    platform,
    window_start,
    window_end,
    views,
    COALESCE(
        platform_retention_percent,
        CASE WHEN video_duration_seconds > 0
             THEN 100.0 * average_watch_seconds / video_duration_seconds
        END
    ) AS retention_percent,
    CASE WHEN views > 0
         THEN ROUND(1000.0 * saves / views, 2)
    END AS saves_per_1000_views,
    CASE WHEN views > 0
         THEN ROUND(1000.0 * shares / views, 2)
    END AS shares_per_1000_views,
    CASE WHEN impressions > 0
         THEN ROUND(100.0 * clicks / impressions, 2)
    END AS ctr_percent,
    source
FROM content_metric_snapshots
ORDER BY platform, window_end DESC, content_id;
```
