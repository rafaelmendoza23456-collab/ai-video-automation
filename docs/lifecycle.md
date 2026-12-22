# Content Lifecycle

**Task:** T003 — Define Content Lifecycle
**Applies to:** T002 MVP scope
**Status:** Proposed for state-diagram review

## Principles

- Isang content job ang may iisang kasalukuyang state. Itala ang bawat transition, timestamp, actor, at dahilan.
- Ang bawat pag-usad ay nangangailangan ng nakasaad na entry condition. Kapag nabigo ang trabaho o hindi natugunan ang kondisyon, huwag itong ilipat sa susunod na success state.
- Draft-only ang MVP. Ang `queued` ay nangangahulugang handa ang review package para sa manual na pag-post; walang koneksyon o aksyong nagpa-publish sa platform. Itinatala lang sa `published` ang kumpirmasyong mano-manong inilagay ng operator.
- Ang `analyzed` ay gumagamit lang ng feedback o metrics na pinasok ng operator o legal at awtorisadong nakuha. Hindi kailangan ang analytics integration.
- Ang assistant at mga local tools ay maaaring gumawa ng draft o output, ngunit operator pa rin ang may pananagutan sa editorial approval at publication.

## State diagram

```mermaid
stateDiagram-v2
    [*] --> submitted
    submitted --> validated: naitala at na-check ang input
    validated --> planned: pasok sa niche, audience, at value test
    planned --> scripted: napili ang idea at outline
    scripted --> checked: handa na ang script at claims para sa pagsusuri
    checked --> voiced: pumasa sa fact-check at human script review
    voiced --> rendered: may narration at captions; na-assemble ang assets
    rendered --> reviewed: matagumpay ang render at kumpleto ang package
    reviewed --> queued: pumasa sa final human review
    reviewed --> scripted: kailangan ng content revision
    queued --> published: kinumpirma at itinala ng operator ang manual na pag-post
    published --> analyzed: naitala ang available na feedback o metrics

    submitted --> failed: invalid input o processing error
    validated --> failed: validation error
    planned --> failed: planning error
    scripted --> failed: drafting error
    checked --> failed: checking error
    voiced --> failed: narration error
    rendered --> failed: render/export error
    reviewed --> failed: review workflow error
    queued --> failed: export/package error

    submitted --> cancelled: kinansela ng operator
    validated --> cancelled: kinansela ng operator
    planned --> cancelled: kinansela ng operator
    scripted --> cancelled: kinansela ng operator
    checked --> cancelled: kinansela ng operator
    voiced --> cancelled: kinansela ng operator
    rendered --> cancelled: kinansela ng operator
    reviewed --> cancelled: kinansela ng operator
    queued --> cancelled: kinansela ng operator

    failed --> submitted: retry matapos ayusin ang sanhi
    failed --> cancelled: isinara ng operator
    cancelled --> [*]
    analyzed --> [*]
```

Ang retry mula `failed` ay bagong attempt sa parehong content job: ibalik ito sa `submitted`, panatilihin ang dating artifacts at error history, at huwag ituring na matagumpay ang output ng nabigong attempt. Ang `cancelled` at `analyzed` ay terminal states; gumawa ng bagong job kung kailangang ipagpatuloy o baguhin ang content.

## State ownership and allowed transitions

| State | Kahulugan / entry condition | Owner | Allowed next state(s) |
|---|---|---|---|
| `submitted` | Naitala ang topic, target audience need, at operator-provided context. | Operator; input workflow records it. | `validated`, `failed`, `cancelled` |
| `validated` | Nasuri ang input para sa completeness, MVP niche, audience fit, at value. Ang hindi pumasa ay hindi uusad. | Operator; validation workflow may assist. | `planned`, `failed`, `cancelled` |
| `planned` | Napili ang isang idea at maikling outline na may malinaw na viewer benefit. | Operator/editor; assistant may suggest options. | `scripted`, `failed`, `cancelled` |
| `scripted` | May editable Filipino/Taglish script, honest hook, at takeaway. | Assistant drafts; operator owns the script. | `checked`, `failed`, `cancelled` |
| `checked` | Na-review ang material claims at source notes; walang unresolved high-risk claim at inaprubahan ng tao ang script. | Operator/editor. | `voiced`, `scripted` (revision), `failed`, `cancelled` |
| `voiced` | May narration sa nag-iisang napiling voice at nabuo ang captions; ang script/voice output ay tugma. | Voice tool produces; operator checks. | `rendered`, `failed`, `cancelled` |
| `rendered` | Na-assemble ang approved/licensed assets at matagumpay ang vertical video render at supporting-file export. | Local render workflow; operator owns asset rights. | `reviewed`, `failed`, `cancelled` |
| `reviewed` | Nakumpleto ng operator ang final checklist: accuracy, sources, hook, rights, captions, audio, visuals, at render. | Operator/project owner. | `queued` (approved), `scripted` (content revision), `failed`, `cancelled` |
| `queued` | Naka-export at handa ang review package para sa manual na pag-post; walang automatic queue o publish integration. | Operator. | `published` (manual confirmation only), `failed`, `cancelled` |
| `published` | Itinala ng operator ang platform, petsa/oras, at link o ibang available na publication reference. Hindi ito state na itinatalaga ng system sa pamamagitan ng pag-post. | Operator. | `analyzed` |
| `analyzed` | Naitala at nasuri ang available na authorized metrics o qualitative feedback, o naitalang walang data. | Operator; analysis may be manual. | Wala — terminal |
| `failed` | Nabigo ang validation o processing step. Nananatili ang error, huling matagumpay na state/artifacts, at dahilan; walang success-shaped fallback. | Workflow records error; operator diagnoses and retries or closes. | `submitted` (retry matapos ayusin ang sanhi), `cancelled` |
| `cancelled` | Itinigil ng operator ang job; itinatago ang dahilan at nagawang artifacts. | Operator. | Wala — terminal |

## Transition requirements

- Itala ang `from`, `to`, actor/owner, oras, dahilan, at kaugnay na artifact o error sa bawat transition.
- I-validate ang entry condition bago magpalit ng state. Kung hindi ito pumasa, panatilihin ang kasalukuyang state o ilipat sa `failed` kung totoong nabigo ang proseso.
- Tanging operator ang maaaring mag-apruba ng `checked → voiced`, `reviewed → queued`, at magtala ng `queued → published`.
- Ang pagbabago sa script pagkatapos ng `checked` ay nagbabalik sa `scripted`; kailangang ulitin ang checking at mga downstream production step bago maaprubahan.
- Ang retry ay hindi nagtatanggal o nag-o-overwrite ng failed attempt. Iugnay ang bagong attempt sa parehong job at panatilihin ang audit trail.
- Ang paglipat sa `published` ay nangangailangan ng operator-provided confirmation. Kung hindi na-post, manatili sa `queued` o piliin ang `cancelled`; huwag mag-imbento ng publication record.
