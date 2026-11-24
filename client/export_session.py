#!/usr/bin/env python3
"""Export a session's work from its event history, at no token cost (reading events is not billed).

Saves every thread's events to client/runs/<session>/threads/, then rebuilds the files the agents wrote
by replaying their `write` and `edit` tool calls in time order into client/runs/<session>/workspace/.
Files created only by bash cannot be rebuilt this way; they are listed. Use it to carry a run's results
to another account or a later session (mount the export, or seed it with seed_corpus.py).

  python client/export_session.py --session sesn_...
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import ABS_PATH, RUNS_DIR, JsonlLog, as_dict, load_env, make_client  # noqa: E402

ROOTS = ("/workspace/", "/mnt/session/outputs/")


def local_path(base: Path, sandbox_path: str) -> Path | None:
    """Map a sandbox path under /workspace or /mnt/session/outputs to a safe local path."""
    p = PurePosixPath(sandbox_path)
    s = str(p)
    if not any(s.startswith(r) or s + "/" == r for r in ROOTS) or ".." in p.parts:
        return None
    rel = s.lstrip("/")
    return base / rel


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description="Export a session's files from its event history (no token cost).")
    ap.add_argument("--session", required=True)
    args = ap.parse_args()
    client = make_client()
    state = RUNS_DIR / args.session
    tdir = state / "threads"
    tdir.mkdir(parents=True, exist_ok=True)

    threads = [as_dict(t) for t in client.beta.sessions.threads.list(args.session)]
    all_events = []
    for t in threads:
        name = (t.get("agent") or {}).get("name") or (t.get("agent") or {}).get("type") or "?"
        events = [as_dict(e) for e in client.beta.sessions.threads.events.list(t["id"], session_id=args.session)]
        log = tdir / f"{re.sub(r'[^A-Za-z0-9_-]', '_', t['id'])}.jsonl"
        log.write_text("".join(json.dumps(e, ensure_ascii=False, default=str) + "\n" for e in events), encoding="utf-8")
        for e in events:
            e["_thread"], e["_agent"] = t["id"], name
        all_events += events
        print(f"  {name:32} {t['id']}  {len(events):4} events  ({t.get('status')})")

    all_events.sort(key=lambda e: (e.get("processed_at") or "", e.get("id") or ""))
    base = state / "workspace"
    files: dict[str, str] = {}
    authors: dict[str, set] = {}
    problems, bash_targets = [], set()
    for e in all_events:
        if e.get("type") != "agent.tool_use" or e.get("evaluated_permission") == "deny":
            continue
        name, inp = e.get("name"), e.get("input") if isinstance(e.get("input"), dict) else {}
        path = inp.get("file_path") or inp.get("path")
        if name == "write" and isinstance(path, str) and isinstance(inp.get("content"), str):
            files[path] = inp["content"]
            authors.setdefault(path, set()).add(e["_agent"])
        elif name == "edit" and isinstance(path, str):
            old, new = inp.get("old_string"), inp.get("new_string")
            if path not in files or not isinstance(old, str) or not isinstance(new, str) or old not in files[path]:
                problems.append(f"{path}: an edit could not be replayed (file written by bash, or text not found)")
                continue
            files[path] = files[path].replace(old, new) if inp.get("replace_all") else files[path].replace(old, new, 1)
            authors.setdefault(path, set()).add(e["_agent"])
        elif name == "bash":
            for p in ABS_PATH.findall(str(inp.get("command", ""))):
                if any(p.startswith(r) for r in ROOTS):
                    bash_targets.add(p)

    written = 0
    for sandbox_path, content in sorted(files.items()):
        target = local_path(base, sandbox_path)
        if target is None:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written += 1
    manifest = {"session": args.session, "threads": len(threads), "events": len(all_events),
                "files_rebuilt": sorted(p for p in files if local_path(base, p)),
                "authors": {p: sorted(a) for p, a in authors.items()},
                "edits_not_replayed": problems,
                "paths_touched_by_bash_not_rebuilt": sorted(bash_targets - set(files))}
    (state / "export_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nRebuilt {written} file(s) into {base}")
    for p in manifest["files_rebuilt"]:
        print(f"  {p}  ({', '.join(manifest['authors'].get(p, []))})")
    if problems:
        print(f"{len(problems)} edit(s) could not be replayed (see export_manifest.json)")
    if manifest["paths_touched_by_bash_not_rebuilt"]:
        print(f"{len(manifest['paths_touched_by_bash_not_rebuilt'])} path(s) touched only by bash were not rebuilt (see export_manifest.json)")


if __name__ == "__main__":
    main()
