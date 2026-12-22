# AI Video Automation

Local-first, draft-only AI-assisted short-form video production for Filipino audiences. The MVP centers on curiosity-led practical knowledge, Filipino/Taglish scripts, human review, and manual publishing.

## Repository layout

- [`docs/product-brief.md`](docs/product-brief.md) — product vision and requirements
- [`docs/mvp-scope.md`](docs/mvp-scope.md) — initial MVP boundaries
- [`docs/lifecycle.md`](docs/lifecycle.md) — job states and transitions
- [`docs/metrics.md`](docs/metrics.md) — technical and content success metrics
- [`docs/roles-and-approvals.md`](docs/roles-and-approvals.md) — roles and approval gates
- [`docs/architecture.md`](docs/architecture.md) — components, data flow, and failure paths
- [`docs/risk-register.md`](docs/risk-register.md) — project risk register
- [`src/providers/`](src/providers/) — provider-neutral Python interfaces, models, registry, and mock adapters

## Publishing policy

The MVP exports review-ready drafts and supporting files. It does not publish to social platforms automatically. Human review and manual posting are required.

## Repository settings

- Visibility: private, to keep early product and implementation materials restricted to the project owner.
- Default branch: `main`.
- Collaborators at setup: repository owner only; required pull-request review is not applicable until collaborators are added.
- Branch protection: not configured. The active GitHub integration denied access to the branch-protection settings API, so this must be enabled by an authorized repository administrator before adding collaborators or relying on protected merges.

## Provider package

The provider interfaces use Python typing and Pydantic models. The uploaded `.pyc` files are retained under the matching `__pycache__` directories as requested; source `.py` files are the maintainable version.
