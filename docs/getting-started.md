# Getting started

You can inspect the project and run its tests without accessing Claude. Live deployment is optional and costs money when agents execute.

## 1. Prerequisites

- Python 3.11+ and Git.
- For live use only: an Anthropic account with Managed Agents access, the `ant` CLI, and credentials supported by the installed SDK.
- Check the [current Managed Agents documentation](https://platform.claude.com/docs/en/managed-agents/) before applying configuration. The repository's vendored platform schema snapshot is dated November 24, 2026; it is not a guarantee of current API compatibility.

The original deployment recorded `ant` 2.13.0 and `anthropic` 2.13.0. These are historical observations, not a dependency lock or a promise that any future SDK release works unchanged.

## 2. Clone and run offline checks

```sh
git clone https://github.com/louji2308/Hack-Agents.git
cd Hack-Agents
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```sh
# macOS / Linux
source .venv/bin/activate
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` instead of `python` in the remaining commands; no system-wide execution-policy change is necessary.

```sh
python -m pip install -r requirements-dev.txt
python tests/validate.py
python tests/test_client.py
```

The client test script substitutes a fake SDK, so simulated connection errors, approval prompts, and budget messages in its output do not indicate live API activity. The final pass/fail summary is the test result.

## 3. Configure your own account — live use only

**Do not reuse IDs in `claude-lock.json` or `claude-lock.backup.json`.** They describe the author's historical deployments.

```sh
python -m pip install -r client/requirements.txt
ant --version
ant auth login
```

Copy the example config:

```powershell
Copy-Item config.example.env .env
```

```sh
# macOS / Linux alternative
cp config.example.env .env
```

Set these values in `.env`:

```dotenv
GM_LOCK_FILE=claude-lock.local.json
GM_BUDGET_CENTS=1000
GM_MAX_ITERATIONS=3
```

The local lockfile is ignored. Leave resource-ID overrides blank to read IDs from that lockfile after deployment. Keep any SDK credentials local; never paste them into issues or commits.

`1000` means **$10**, not 1,000 tokens. A small budget may pause the run before a useful result. The default in `config.example.env` is $150, so do not skip reviewing it.

## 4. Review an MVP deployment plan

Before changing the environment, check current platform documentation and review `environment.yaml`, including its QNX-specific allowed hosts. No platform configuration was changed during the repository reorganization.

The following PowerShell example names every MVP resource explicitly. Do **not** use `ant apply .`: directory inference does not cover this repository's nested layout.

```powershell
$resources = @(
  "environment.yaml",
  "memory/grandmaster-corpus.yaml",
  "memory/grandmaster-lessons.yaml",
  "skills/funnel-protocol",
  "skills/long-running-ops",
  "skills/schemas",
  "skills/dossier-template",
  "skills/reverse-engineering",
  "skills/certification",
  "agents/seats/evidence-auditor.md",
  "agents/seats/reverse-engineer.md",
  "agents/seats/prior-art-hunter.md",
  "agents/seats/judge-simulator.md",
  "agents/seats/meta-reviewer.md",
  "agents/seats/cold-reader.md",
  "agents/orchestrator-mvp.md"
)
ant apply --lock-file claude-lock.local.json --dry-run @resources
```

The original MVP planned 16 resources. Review the actual plan against your installed CLI and account; dry-run is a deployment planning operation, not part of offline tests.

**Only after explicit operator approval**, apply the same list:

```powershell
ant apply --lock-file claude-lock.local.json @resources
```

This creates or updates remote resources. Keep the local lockfile for that account and workspace.

## 5. Prepare event inputs and certification data

- Fill a brief using [the brief template](../templates/hackathon_brief.md).
- Prepare winner and non-winner references using [the benchmarks template](../templates/winner_benchmarks.md).
- Review the [input-preparation prompt](spec/builder-prompts.md) for provenance and sealed test-set requirements.
- Put private answer keys under `client/keys/`. Never upload or seed them into a mounted store.
- Prepare held-out packages with placements removed. Review them with `python client/seed_corpus.py corpus_seed/ --dry-run`; actual seeding writes remote memory and needs separate approval.
- For the MVP tournament, supply your own candidate directory. The [QNX case study](../case-studies/qnx-global-hackathon/README.md) is historical example data, not an unbiased held-out test.

## 6. Start an attended MVP session

After deploying, preparing inputs/certification data, and approving the spend, this example uses the case-study inputs and candidate files:

```powershell
python client/run.py start --mvp --event qnx-example --brief case-studies/qnx-global-hackathon/brief.md --benchmarks case-studies/qnx-global-hackathon/benchmarks.md --candidates case-studies/qnx-global-hackathon/candidates --create-run-store --budget-cents 1000
```

**This uploads files, creates a run store/session, and can incur charges.** Do not run it merely to test installation. The client shows a plan and asks before creating resources; avoid `--yes` for a first run.

The MVP is a reduced evaluation workflow, not a cheap execution of all stages. Use [Operations](operations.md) for follow-up messages, budget changes, staged exports, and full-run caveats.
