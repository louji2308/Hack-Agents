# Project: Hack-Agents (Level-6 Hackathon Grandmaster / Claude Managed Agents)

## Source of truth
- `docs/spec/build-file.md` is the specification. Everything built here comes from it.
- `docs/spec/builder-prompts.md` holds the build instructions (Prompt 1) and input-preparation instructions (Prompt 2).
- `docs/build-report.md` (originally `BUILD_REPORT.md`) records file-to-section mapping, deviations from the live docs, and decisions needed. `BUILD_REPORT D2`-style comments refer to its decision identifiers.
- `docs/README.md` indexes the current guides and maps historical paths to the organized layout.

## Rules for every session in this repo
1. Copy blocks tagged `[SYSTEM:...]`, `[SKILL:...]`, `[RUBRIC:...]`, `[CONFIG]` verbatim. Never paraphrase or "improve" the 12 Laws, seat cards, funnel, rubric or schemas. Untagged text is explanation for humans only.
2. Before writing or changing config, check the live docs at https://platform.claude.com/docs/en/managed-agents/ (agent-setup, tools, environments, skills, multiagent-orchestration, workflow-runs, define-outcomes, memory, files, budgets, vaults). If they differ from the build file, follow the docs and log the difference in docs/build-report.md.
3. Never run anything that creates resources or spends money without my explicit approval in the current conversation: `ant apply`, `ant beta:sessions create`, file uploads, memory-store writes, any API call to api.anthropic.com.
4. Never write secrets into the repo. `.env`, `client/keys/` and `client/lesson_queue/` are git-ignored. API keys for third-party services go into Managed Agents vaults.
5. Work in the phases from Prompt 1. At the end of each phase, stop, summarize in 5 lines, and wait.
6. Seat agents must never contain a `multiagent` block (delegation is one level deep).

## Commands
- Sign in: `ant auth login`
- Create/update resources (only after approval): `ant apply <files>`. IDs go to `claude-lock.json`; commit it.
- Static checks: `python tests/validate.py`
- Offline client tests: `python tests/test_client.py`
- Personal deployments: use `--lock-file claude-lock.local.json` and set `GM_LOCK_FILE` accordingly; this local lockfile is ignored. Existing tracked lockfiles are historical account-specific deployments.

## Platform notes
- Beta header `managed-agents-2026-04-01`; memory-store management calls use `agent-memory-2026-07-22` (never both on one request).
- Model IDs: `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`.
- Environment networking: under `limited`, `web_search` and `web_fetch` reach only hosts in `allowed_hosts` (with none listed they return nothing). Keep the curated list in `environment.yaml` and add per-event hosts.
