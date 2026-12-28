# ADR 0001: Core technology stack

- Status: Accepted
- Date: 2026-12-28

## Context

Sentinel Review is a GitHub App that receives pull request webhooks,
runs security scanners on the changed code, and posts review comments.
The stack needs to:

- reply to GitHub webhooks quickly (GitHub expects a response within
  10 seconds), with slower work done in the background
- run Python-based security tools such as Bandit and Semgrep
- be small enough for one developer to build, test and explain

## Decision

Use Python 3.12 with FastAPI for the web service and GitHub Actions
for CI. PostgreSQL (storing review runs) and Redis (background job
queue) will be added in later weeks when they are needed.

## Reasons

- **Python:** my strongest language, and the security scanners I plan
  to use (Bandit, Semgrep) are installed and run from Python.
- **FastAPI:** small and simple for an API with a few endpoints.
  It validates request data using type hints, supports async for
  handling webhooks, and generates API docs automatically at `/docs`.
- **GitHub Actions:** runs next to the code and pull requests, needs
  no extra account or service, and is free for public repos.

## Alternatives considered

- **Django:** I know it well from previous projects, but it includes
  an ORM, admin panel and templates that this small API service does
  not need. That would add setup and code I'd have to maintain
  without using.
- **Flask:** lightweight like FastAPI, but has no built-in request
  validation or automatic API docs, so I would need to add extra
  libraries to get the same features.

## Consequences

- Easier: a small, readable codebase where each part is easy to test
  and explain; type hints are checked by both FastAPI and mypy.
- Harder: FastAPI includes less than Django, so I will need to add
  and configure database tools (SQLAlchemy, Alembic) myself.
- Risk: FastAPI is a new framework for me, so early work may take
  longer while I learn it.
