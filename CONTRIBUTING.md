# Contributing

Hack-Agents is a personal project; focused bug reports, documentation fixes, and reproducible improvements are welcome.

## Local setup and checks

Use Python 3.11+ and a virtual environment. From the repository root:

```sh
python -m pip install -r requirements-dev.txt
python tests/validate.py
python tests/test_client.py
git diff --check
```

These are offline checks. `tests/test_client.py` is a standalone script, not a conventional pytest-discovered suite; run the commands above even if you also use pytest.

Install `client/requirements.txt` separately only if you need the real SDK. CI does not need credentials, platform access, or a deployment.

## Source-of-truth rules

- [The build file](docs/spec/build-file.md) is the original specification.
- Do not paraphrase tagged `[SYSTEM:...]`, `[SKILL:...]`, `[RUBRIC:...]`, or `[CONFIG]` blocks in extracted files.
- Keep the 12 Laws, seat cards, funnel, rubric, and schemas consistent with the specification.
- Before changing Managed Agents configuration, consult the [live platform documentation](https://platform.claude.com/docs/en/managed-agents/). Record intentional adaptations in [the build report](docs/build-report.md).
- Keep schemas in `schemas/` and `skills/schemas/` identical.
- Preserve LF line endings: prompt/config hashes are sensitive to byte changes.

The `BUILD_REPORT D2`-style comments in agent configurations refer to the original decision identifiers in `docs/build-report.md`; they are not file paths.

## Scope and evidence

- Use a branch and keep changes focused; prefer `docs:`, `fix:`, `test:`, or `chore:` commit prefixes.
- Add an offline regression test for client behavior changes.
- Keep runtime definitions in their existing directories; organize human-facing guides under `docs/`.
- Treat `case-studies/*/evidence/` as historical records. Do not silently rewrite measurements, claims, timestamps, session paths, or exported manifests.
- Label inferred conclusions and incomplete validation honestly. A successful Linux spike is not proof that code ran on QNX.
- Update links, CLI examples, and the changelog when moving or changing public material.

## Secrets and paid operations

Never commit API keys, `.env` files, private scoring keys, raw personal run logs, or queued lessons. `.gitignore` is a safeguard, not a substitute for reviewing the staged diff.

Do not apply deployments, create or resume sessions, upload files, or write platform memory as part of routine testing. Obtain explicit operator approval before any live platform operation. A `--yes` flag removes a confirmation; it does not make an operation free.

Use [SECURITY.md](SECURITY.md) for vulnerabilities, not a public issue containing secrets.

## Pull request checklist

1. Explain the change and its motivation.
2. Include reproduction steps or before/after behavior.
3. Run both offline check commands and `git diff --check`.
4. Confirm protected prompt blocks and evidence remain intact.
5. Review the staged diff for credentials and unintended account-specific changes.
6. Update affected documentation.

Please follow the [code of conduct](CODE_OF_CONDUCT.md).
