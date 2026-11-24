# Vendored platform schemas

Copies of the `ant apply` JSON Schemas, downloaded on 2026-11-24 so `tests/validate.py` can check
agent, environment and memory-store files offline:

- https://platform.claude.com/schemas/ant/beta/agent.json
- https://platform.claude.com/schemas/ant/beta/environment.json
- https://platform.claude.com/schemas/ant/beta/memory_store.json

Beta APIs change: re-download them before each build (same URLs) and re-run `python tests/validate.py`.
