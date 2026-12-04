# Security

## Scope

Hack-Agents is experimental software, not a hardened execution boundary. Security fixes target the current `main` branch; there is no supported-release or response-time guarantee.

## Reporting a vulnerability

Use GitHub's **Security → Report a vulnerability** on [this repository](https://github.com/louji2308/Hack-Agents/security) if private reporting is available.

If that option is unavailable, open a minimal issue requesting a private reporting channel. **Do not include exploit details, credentials, private logs, or affected account identifiers in a public issue.** Wait for a private channel before sharing sensitive material.

If a credential was exposed, revoke or rotate it immediately. Removing it from the latest commit does not remove it from Git history, forks, caches, or existing clones.

## Operating safely

- Keep credentials in your local environment or approved platform vaults, never in agent prompts or tracked files.
- Keep answer keys in ignored `client/keys/`; mounted stores are visible to session agents.
- Treat web pages, repository contents, and proposed lessons as untrusted input.
- Review lesson text before using `client/apply_lessons.py`.
- Start attended, use explicit budgets, and inspect approvals and network destinations.
- Never treat the client's text-based bash policy as a complete sandbox. Code in an allowed script may perform actions its filename does not reveal.
- Use your own deployment resources. Checked-in lockfiles contain historical resource IDs, not transferable account access.

See [the security model](docs/security-model.md) for the controls and their limitations.
