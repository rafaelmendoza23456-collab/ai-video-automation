# MVP Scope — AI Video Automation System

**Task:** T002 — Define MVP Boundaries
**Document owner:** Project Owner / Operator
**Status:** Proposed scope for review
**Market:** Philippines
**Release principle:** Small, testable, draft-only

## 1. MVP decision

The first release will help one solo creator produce a review-ready short video about practical digital literacy for Filipino working adults. It will take one topic through idea and script drafting, source notes, narration, captions, and a vertical video export. The creator reviews and approves every output; publishing remains manual.

The MVP is a production assistant, not an autonomous channel manager. It must be useful and testable without social-platform integrations, trend scraping, analytics APIs, or paid AI services.

## 2. Fixed choices for the first release

| Dimension | MVP choice |
|---|---|
| Niche | Curiosity-led practical knowledge focused on everyday digital literacy (for example, why suspicious messages work and how to manage basic privacy settings). Avoid high-impact financial, medical, legal, and political advice. |
| Audience | Filipino working adults aged 25–40 in the Philippines who want clear, practical help with everyday digital tasks. This is a pilot hypothesis, not a claim about all working adults. |
| Language | Modern Filipino, using natural Taglish only when it is clearer or more familiar. |
| Format | One platform-neutral vertical video template, 9:16, targeting 1080 × 1920 and 30–60 seconds. |
| Structure | Honest hook → brief context → one explanation or practical step → takeaway → optional, non-pressuring CTA. |
| Voice | One consistent, conversational adult Filipino narration voice: clear, warm, and matter-of-fact. Use one configured voice/preset for the pilot; no voice cloning. |
| Publishing | Draft-only and export-first. No automatic upload or public posting. |
| Primary value | Give the viewer one useful, understandable action or insight; curiosity and light entertainment may support it, not replace it. |

## 3. MVP user and workflow

**Primary user:** One creator/operator working on a Windows computer, with limited development time and a preference for free or open-source tools.

1. Enter one topic and a short explanation of the audience need it addresses.
2. Validate that the topic fits the niche and is suitable for a short video.
3. Generate or prepare one idea, hook, and script draft in Filipino/Taglish.
4. Record material claims and source references; flag uncertain or high-risk claims for human review. Do not invent sources or treat generated text as evidence.
5. Review and edit the script and claims before production.
6. Generate narration with the one configured voice, prepare synchronized captions, and assemble approved/licensed visuals in the single template.
7. Render a review-ready MP4 and export the script, captions, metadata draft, source notes, and review checklist together.
8. The operator reviews the complete package. Any eventual publication happens manually outside the MVP.

The workflow may use a small number of local steps or modules. Separate autonomous agents, services, or a complex dashboard are not required.

## 4. Included

- Manual topic intake and basic niche/audience/value validation.
- One idea and script draft per job, with a clear takeaway and an honest hook.
- Source and fact-check notes for material factual claims, plus a human review gate.
- One narration voice and one vertical video template.
- Caption generation, metadata drafts, and a review-ready video export.
- File-based job records with basic status, errors, and production notes.
- A review checklist covering accuracy, source notes, hook/content consistency, captions, audio, visual rights, and final render.
- Local/manual operation and repeatable test inputs so the core workflow can be developed and tested without connecting a social platform or paid AI provider.

Where an optional generation provider is unavailable, the operator must be able to supply or edit the script and narration input manually and continue through the remaining workflow. A missing integration must produce a visible status or error, not a false success.

## 5. Explicitly out of scope

- Automatic or scheduled publishing, cross-posting, or platform account connections.
- Platform APIs, platform analytics, trend scraping, or unauthorized data collection.
- Multiple niches, audience segments, languages, templates, or narration voices.
- Personalized content for individual viewers, automatic comment/DM replies, or community management.
- Guaranteed views, virality, or audience-growth outcomes.
- Required paid AI services, proprietary model training, or complex multi-agent orchestration.
- Advanced dashboards, automated performance optimization, and large-scale content queues.
- Automatic approval of factual, sensitive, copyright, or safety decisions.

## 6. Independence and operating boundaries

The core MVP must run as a single-creator workflow using local files and manually supplied inputs. Social distribution and analytics integrations are not prerequisites for building, testing, rendering, or reviewing an output. Optional AI generation may speed up drafting, but must not be the only way to test the workflow; fixed sample inputs and manual editing must support repeatable tests.

Use only original, public-domain, or appropriately licensed/permitted media. Keep source and license information with the project. Treat external text as untrusted input. Store credentials outside source files and prompts. Track failures and usage/costs when an external provider is used.

## 7. MVP completion criteria

The MVP is ready for pilot review when the operator can, using local/manual inputs and without social-platform APIs:

- Process a topic that passes the niche and audience-value checks, and reject or flag one that does not.
- Produce an editable script draft, with source/fact-check notes for material claims and clear flags for unresolved claims.
- Generate or supply narration using the single configured voice, and create readable, synchronized captions.
- Render a 9:16 review-ready MP4 in the selected template and export the supporting files as one review package.
- Record job status and surface a failed or unavailable step without marking the job complete.
- Keep the output in draft state until the operator completes the review checklist; provide no publish action.

Before calling the workflow stable, complete **3–5 end-to-end test videos**. Review every video; do not approve any with an unresolved high-risk claim, known rights issue, misleading hook, unreadable captions, or render/audio defect. Track time, direct cost, rework, and errors per video as provisional pilot measures, not guaranteed targets.

## 8. Review and change control

This scope carries forward the product brief’s curiosity-led practical direction, Filipino-first language, platform-neutral master export, human approval, and value-before-virality principle. The chosen niche and audience segment are initial pilot decisions. Change them only after documenting the reason and reviewing pilot evidence; do not expand the MVP simply to add integrations or content variants.

**Scope review:** Project owner/stakeholder approval is required before implementation scope is frozen.
