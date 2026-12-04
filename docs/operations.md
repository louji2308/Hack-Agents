# Operations

Run commands from the repository root. Commands that contact the platform require explicit operator approval; examples here are instructions, not operations performed by this repository's CI.

## Client commands

| Script / command | Purpose | Platform effect |
|---|---|---|
| `python tests/validate.py` | Configuration, specification, schema, and offline regression checks | None |
| `python tests/test_client.py` | Fake-SDK client regression tests | None |
| `python client/run.py --help` | List CLI commands | None |
| `run.py start` | Upload inputs, optionally create a store, start/follow a session | Writes; session spend |
| `run.py resume` | Reattach, optionally send messages/outcome or change budget | Reads; optional writes; active sessions may spend |
| `run.py message` | Send one steering message without following | Write; may trigger work |
| `run.py download` | Download session outputs | Remote reads |
| `export_session.py` | Reconstruct files from event history | Remote reads; local writes |
| `seed_corpus.py --dry-run` | Review a local memory seeding plan | None |
| `seed_corpus.py` | Seed missing corpus memories | Remote writes |
| `apply_lessons.py` | Review and approve queued lessons | Remote reads and approved writes |
| `probe_web.py` | Create a small live connectivity-check session | Session spend |

See each command's `--help` before using it. `--yes` bypasses confirmation; it does not change an operation's billing or privacy implications.

## Budgets and execution modes

Budgets are whole **US cents**: `1000` = $10, `15000` = $150. The default configuration uses $150. Set an explicit budget per run and monitor the Console; recorded QNX sessions paused slightly above their nominal caps, so do not interpret a cap as an exact invoice guarantee.

- **Attended:** the operator answers checkpoints and approvals. Start here.
- **Unattended:** the client denies escalated commands and may send up to three continuation nudges if the lead stops early. Defaults and assumptions should be disclosed in the output.
- **MVP:** six seats and selected stages only; the full dossier outcome is not applicable.
- **Staged full run:** `--no-outcome` can stop short of final forging; use an operator note to scope work explicitly.

No paid run is required to validate repository changes.

## Reattach and steer

Replace `SESSION_ID` with your actual session ID:

```sh
python client/run.py resume --session SESSION_ID
python client/run.py message --session SESSION_ID --text "Report current progress and wait for my next instruction."
python client/run.py download --session SESSION_ID
```

At an attended prompt:

- `/detach` leaves the client; it is **not a remote stop or pause command**.
- `/done` downloads outputs and exits; do not assume it stops remote work.
- `/outcome` sends the Level-6 rubric where applicable; it is refused in MVP mode.

Budget changes can permit additional spend:

```sh
python client/run.py resume --session SESSION_ID --budget-cents 2000
```

Use the Console to verify the remote state and billing. Do not assume closing a terminal stops agent work.

## Exports and staged sessions

```sh
python client/export_session.py --session SESSION_ID
```

The exporter reads events and reconstructs `write`/`edit` calls under:

```text
client/runs/SESSION_ID/
├── threads/
├── workspace/
│   ├── workspace/
│   └── mnt/session/outputs/     # when output writes were reconstructable
└── export_manifest.json
```

Files created only through bash **cannot be reconstructed** from those calls. The manifest lists missed edits and paths touched only by bash; inspect it before claiming an export is complete. Reading history is not model-token generation, but still involves account access and sensitive data.

To restore an exported workspace into a new staged session, first copy only the reconstructed `/workspace` contents to a separate staging folder **outside `client/runs/`**. The client deliberately refuses uploads from that private log directory, including its subdirectories.

For example, in PowerShell, replace `SESSION_ID` and prepare a new temporary folder:

```powershell
$staging = Join-Path ([System.IO.Path]::GetTempPath()) ("hack-agents-prior-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $staging | Out-Null
Get-ChildItem -LiteralPath "client/runs/SESSION_ID/workspace/workspace" -Force |
  Copy-Item -Destination $staging -Recurse -Force
```

Review that folder for credentials, answer keys, private source material, and unnecessary files before uploading. Do not copy the session's parent directory, thread logs, or approval history.

Pass `--prior "$staging"` to `python client/run.py start` alongside the usual brief, benchmarks, event, run-store, and budget flags. Choose `--mvp` only if you want the reduced workflow; a full run requires your own full-orchestrator deployment. A new session and uploads need separate approval.

## Multiple accounts

`GM_LOCK_FILE` selects a deployment lockfile. Use `claude-lock.local.json` for a personal deployment, or ignored `claude-lock.local.<account>.json` files for separate accounts. Never assume a session or resource ID from one account can be used in another.

The committed `claude-lock.json` and `claude-lock.backup.json` are historical deployment records. They are retained deliberately, not used as defaults for a new user's setup.

## Lesson review

Proposed lessons stay in ignored `client/lesson_queue/` until operator review. `client/apply_lessons.py` shows the text, escapes suspicious hidden characters, and only writes approved lessons. A resumed write can recognize a lesson already stored after a lost response.

Do not automatically approve all lessons or seed private answer keys into shared memory.

## Known limitations

- The complete protocol has not been demonstrated end to end in the public case study. Stages 6–9 did not run; there was no final tournament or Cold Reader validation.
- Agent/model names and beta APIs reflect a dated platform snapshot. Recheck live documentation before deployment changes.
- The original QNX run hit a workflow routing mismatch: `red-team` was requested as a workflow agent, but is configured only as a subagent. The lead re-planned; the underlying configuration remains unchanged. Review this before a new full run rather than silently changing protected blocks.
- Concurrent writes to shared JSON/JSONL state remain a recorded risk.
- Tool event shapes may not always expose paths/URLs as expected; audit output can report `inputs_not_parsed`.
- Bash approvals are text-based defense in depth, not a complete program analyzer or a security guarantee.
- Full local logs and some bash-produced artifacts are not in the public evidence set. A clean clone is not a complete replay package.
- `environment.yaml` and `probe_web.py` still include QNX-specific destinations. New events need a deliberate allowlist/probe review.

## Troubleshooting

| Symptom | Check |
|---|---|
| Missing IDs | `GM_LOCK_FILE`, the account/workspace, and whether your own deployment succeeded |
| Authentication failure | Installed CLI/SDK credential support and current account access; never dump credentials into logs |
| Web calls blocked | Agent tool settings, environment allowed hosts, and Console organization capabilities |
| Budget pause | Console remote state; approve any budget increase explicitly |
| Static validation failure after prompt edits | Protected source blocks, bundled schema copies, and declared adaptations |
| Export incomplete | `edits_not_replayed` and `paths_touched_by_bash_not_rebuilt` in the manifest |
| Apparent errors during offline tests | Fake-SDK tests intentionally simulate failures; inspect the final pass/fail count |
