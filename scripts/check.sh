#!/usr/bin/env sh
set -eu

uv run ruff format --check .
uv run ruff check .
uv run mypy
uv run pytest --cov --cov-report=term-missing --cov-fail-under=80
requirements_file=$(mktemp)
trap 'rm -f "$requirements_file"' EXIT
uv export --locked --no-dev --no-emit-project --format requirements-txt > "$requirements_file"
uv run pip-audit --strict --requirement "$requirements_file"
