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
- [`docs/database-schema.md`](docs/database-schema.md) — proposed data model
- [`docs/engineering-backlog-status.md`](docs/engineering-backlog-status.md) — T010–T148 implementation status and manual blockers
- [`src/providers/`](src/providers/) — provider-neutral Python interfaces, models, registry, and mock adapters

## Prerequisites and local setup

- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- Git

```sh
git clone https://github.com/rafaelmendoza23456-collab/ai-video-automation.git
cd ai-video-automation
uv sync --locked --all-groups
cp .env.example .env
uv run pytest
```

Run local quality checks with `sh scripts/check.sh`, and install the optional local Git hooks with `uv run pre-commit install`.

## Environment variables

Settings use the `AI_VIDEO_` prefix. See [`.env.example`](.env.example) for names and safe defaults. The default providers are mocks; external-provider credentials are optional until an adapter is explicitly configured. Never commit `.env` or paste credentials into prompts or logs.

## License and contributions

This repository currently has no `LICENSE`; public visibility does not grant permission to reuse the code. See [`CONTRIBUTING.md`](CONTRIBUTING.md) before proposing changes. A license decision is pending project-owner approval.

## Publishing policy

The MVP exports review-ready drafts and supporting files. It does not publish to social platforms automatically. Human review and manual posting are required.

## Repository settings

- Visibility: public, as requested to make the GitHub ruleset enforceable on the current plan. Review the full history and all files before sharing additional sensitive material.
- Default branch: `main`.
- A `Protect main` ruleset is active and requires pull requests, prevents deletion, and currently requires one approval. There is only one collaborator (the owner), so an independent approval is unavailable. Set required approvals to 0 until a collaborator can review, then restore the requirement to 1.
- The ruleset does not yet list a force-push blocking rule; enable it in repository settings. Configure the `quality` and `codeql` status checks as required after the first successful CI runs register those check names.
- The initial CI run is awaiting repository-owner approval (`action_required`) in the Actions tab. Approve it before expecting PR status checks.

## Provider package

The provider interfaces use Python typing and Pydantic models. The uploaded `.pyc` files are retained under the matching `__pycache__` directories as requested; source `.py` files are the maintainable version.
