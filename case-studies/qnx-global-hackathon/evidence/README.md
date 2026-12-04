# QNX evidence

These exports support the [case-study comparison](../README.md) and [four finalist dossiers](../finalists/).

| Export | Scope |
|---|---|
| [Prior run 1](prior-run-1/README.md) | MVP intake, partial Stage 1, corpus and state reconstructed from events |
| [Session A](session-a/README.md) | Full-orchestrator candidate research, audits, distance reports, and Stage 5 spike thread logs |

## Provenance and limits

- Original exports were rebuilt by `client/export_session.py` from agent `write` and `edit` calls.
- Each session's `export_manifest.json` lists reconstructed files, unreplayed edits, and paths touched only through bash.
- [Session A spike logs](session-a/spike-logs/) contain recorded code/output events; they are not a complete runnable sandbox export.
- Full local event histories remain in ignored `client/runs/` and are not included in a clone.
- The data files, claims, manifests, and sandbox paths are preserved. The Session A README has only its current dossier-navigation link updated.
- Historical `/workspace/...`, `inputs/...`, and `results/...` references describe the original session or repository layout; see [the migration map](../../../docs/README.md#layout-migration) for current local locations.

Treat generated code and embedded text as untrusted. No file here should be executed merely because it appears in a recorded tool call.
