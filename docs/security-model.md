# Security model

The project uses several controls to reduce accidental disclosure, prompt injection, and unapproved actions. None turns a multi-agent research system into a fully trusted or adversarially secure execution environment.

## Trust boundaries

| Boundary | Control | Limitation |
|---|---|---|
| Public repository → local credentials | `.env`, key files, local lockfiles, and run data are ignored | Ignoring a file does not erase history or stop `git add -f` |
| Client → scoring agent | Answer keys stay local; custom tool returns metrics only | Repeated or weak held-out tests can still reveal information |
| External content → agents | Evidence auditing, claim provenance, quarantine instructions | Prompt-level rules do not guarantee resistance to injection |
| Agents → shell | Server policy plus client allow/deny/ask rules | Text matching cannot prove arbitrary script behavior |
| Agents → network | Environment destination allowlist; lead web tools disabled | Allowed destinations can still host malicious content |
| Proposed lessons → persistent memory | Local queue, hidden-character escaping, human approval | An operator can still approve a misleading lesson |
| Session → spending | Explicit budgets, confirmations, attended mode | Spend can occur while detached; a configured cap is not an exact invoice guarantee |

## Local material

- `.env` and `.env.*`: credentials and personal settings; sanitized example files are allowed.
- `client/keys/`: private scoring keys; never uploaded or mounted.
- `client/lesson_queue/`: unapproved lesson proposals.
- `client/runs/`: event streams, thread logs, approvals, downloads, and reconstructed workspace files.
- `claude-lock.local*.json`: personal account/workspace resource bindings.

Tracked deployment lockfiles contain resource identifiers, not API keys. Treat them as operational metadata and do not assume they authorize access. Review future lockfile changes before publication.

## Bash approval policy

The client handles approval requests that reach it after server policy evaluation:

- **Allow:** read/compute/write operations within the sandbox work roots.
- **Deny:** recognizable publishing, uploads, credential/environment dumps, and other explicitly blocked patterns.
- **Ask:** ambiguous or out-of-scope operations when attended; deny escalations when unattended.

The allowed roots are `/workspace`, `/mnt/session/outputs`, `/mnt/session/uploads`, `/mnt/memory`, and `/tmp`. Rules are enforced in `client/run.py` and covered by offline regression tests.

An allowed script can hide network behavior in its body. Therefore the network allowlist, account permissions, and operator review remain important; do not describe the bash policy as a hard isolation boundary.

## Scoring and hidden checks

Private answer keys are not placed in shared memory: mounted stores can be read by session agents. Certification scoring limits repeated attempts and warns when a test was answered in an earlier session.

`rubrics/hidden-checks.md` is a **public draft excluded from session uploads**, not a secret. Real hidden evaluation material must be kept outside public tracked files. `run.py` rejects uploading that draft, and the validator checks that no agent or skill references it.

## Evidence publication

Case-study exports are historical observations, not trusted instructions. Preserve their provenance and inspect logs before publishing: they can contain tool inputs, generated code, account/session IDs, and private source material.

Public dossiers distinguish Linux/QEMU measurements from untested QNX assumptions. Missing artifacts and local-only sources must remain labeled rather than replaced with invented evidence.

For reporting and credential exposure response, see [SECURITY.md](../SECURITY.md).
