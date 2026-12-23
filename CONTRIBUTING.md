# Contributing to CIP

## Branches and commits

- `main` must remain deployable; do not develop features directly on it once branch protection is enabled.
- Use short-lived branches such as `feat/cip-011-provider-contract`, `fix/cip-002-config` or `docs/cip-001-git-policy`.
- Keep each change scoped to one roadmap item or a tightly related set.
- Commit messages should state the outcome in imperative form and include the stable CIP identifier when applicable.
- Do not rewrite shared branch history. Merge through reviewed pull requests when repository collaboration begins.

Recommended GitHub protection for `main`:

- Require a pull request and at least one approval.
- Require CI checks before merge.
- Block force pushes and branch deletion.
- Enable secret scanning and dependency alerts when available.

## Secrets and generated files

- Never commit `.env`, private keys, tokens, exchange credentials, database dumps or production logs.
- Commit `.env.example` only with non-secret placeholders.
- Before committing, run `git status --short` and `git diff --cached`.
- If a secret is committed, revoke/rotate it immediately; deleting it in a later commit is insufficient.
- `package-lock.json`, `backend/uv.lock`, `.python-version`, `.node-version` and Dockerfiles are reproducibility inputs and must be versioned.
- Virtual environments, `node_modules`, caches, coverage and build output must remain ignored.

## Required validation

Run the checks relevant to the change:

```powershell
cd backend
uv sync --frozen
uv lock --check
uv run ruff check .
uv run ruff format --check .
uv run mypy app tests
uv run pytest

cd ..\frontend
npm ci
npm run lint
npm run format
npm run typecheck
npm test
npm run build
npm audit --audit-level=high

cd ..
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Do not claim a check passed if it was skipped or failed before collecting tests.
GitHub Actions must stay green on pull requests and pushes to `main`.

## Scope and documentation

- Do not begin a roadmap iteration without approved scope.
- Update `docs/IMPLEMENTATION_CHECKLIST.md`, `docs/PROJECT_STATUS.md` and `docs/DEVELOPMENT_LOG.md` with actual evidence.
- V1 must not include real trading, exchange credentials, withdrawals or leverage.
