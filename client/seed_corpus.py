#!/usr/bin/env python3
"""Seed the grandmaster-corpus memory store from a local folder (build file Part 12.8: "Seed before
the first run"). The folder mirrors store paths, for example:

  corpus_seed/genomes/<event>/<project>.json      -> /genomes/<event>/<project>.json
  corpus_seed/principles.md                       -> /principles.md
  corpus_seed/window_ledger.json                  -> /window_ledger.json
  corpus_seed/gauntlets/<seat>/questions.json     -> /gauntlets/<seat>/questions.json
  corpus_seed/gauntlets/S8/heldout_<event>.md     -> sealed retrodiction packages (placements stripped)
  corpus_seed/certification/status.json           -> /certification/status.json

  python client/seed_corpus.py corpus_seed/ --dry-run   # show the plan; write nothing
  python client/seed_corpus.py corpus_seed/             # asks, then creates memories that do not exist yet

Answer keys never go into a store (Parts 8.2, 9.4): every session can read every mounted store. The
script refuses files from client/keys/, files named keys_*, and JSON that looks like a placement key.
Existing memories are left untouched (edit them in the Console, or delete and re-seed).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import KEYS_DIR, load_env, make_client, setting  # noqa: E402

TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".txt"}
MAX_BYTES = 100_000  # Part 9.4 / memory docs: 100 kB per memory
PLACEMENT = re.compile(r"^\s*(\d+\s*(st|nd|rd|th)?(\s+place)?|winner|finalist|sponsor.*|hm|honou?rable mention|none|no placement)\s*$", re.I)


def looks_like_key(path: Path, text: str) -> str | None:
    """Return a reason if the file looks like an answer key; None otherwise."""
    resolved = path.resolve()
    if KEYS_DIR.resolve() in resolved.parents:
        return "it is inside client/keys/"
    if path.name.lower().startswith("keys_") or "answer" in path.stem.lower():
        return "its name marks it as an answer key"
    if path.suffix == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return None
        if isinstance(data, dict):
            if any(k in data for k in ("placements", "positives", "actuals", "outcomes", "top3")):
                return "it has answer-key fields (placements/positives/actuals/outcomes/top3)"
            values = list(data.values())
            if values and all(isinstance(v, (str, int)) and not isinstance(v, bool) and PLACEMENT.match(str(v)) for v in values):
                return "it maps names to placements"
    return None


def plan(folder: Path) -> tuple[list[tuple[Path, str]], list[str]]:
    todo, refused = [], []
    for f in sorted(p for p in folder.rglob("*") if p.is_file()):
        rel = "/" + f.relative_to(folder).as_posix()
        if f.suffix not in TEXT_SUFFIXES:
            refused.append(f"{rel}: not a text file ({f.suffix or 'no suffix'})")
            continue
        if f.stat().st_size > MAX_BYTES:
            refused.append(f"{rel}: larger than 100 kB; split it into smaller memories")
            continue
        text = f.read_text(encoding="utf-8")
        reason = looks_like_key(f, text)
        if reason:
            refused.append(f"{rel}: refused because {reason}")
            continue
        todo.append((f, rel))
    return todo, refused


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description="Seed the grandmaster-corpus memory store from a local folder.")
    ap.add_argument("folder", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--yes", action="store_true", help="do not ask before writing")
    args = ap.parse_args()
    if not args.folder.is_dir():
        raise SystemExit(f"Not a folder: {args.folder}")
    todo, refused = plan(args.folder)
    for r in refused:
        print("  skip  " + r)
    if not todo:
        raise SystemExit("Nothing to seed.")
    store_id = setting("GM_CORPUS_STORE_ID", "./memory/grandmaster-corpus.yaml", required=not args.dry_run)
    print(f"{len(todo)} file(s) for the corpus store {store_id or '(not created yet)'}:")
    for _, rel in todo:
        print("  " + rel)
    if args.dry_run:
        return
    if not args.yes and input("Write these memories? [y/N] ").strip().lower() not in ("y", "yes"):
        raise SystemExit("Cancelled; nothing was written.")
    client = make_client()
    existing = {getattr(m, "path", None) for m in client.beta.memory_stores.memories.list(store_id, path_prefix="/")
                if getattr(m, "type", "memory") == "memory"}
    for f, rel in todo:
        if rel in existing:
            print(f"  exists, left unchanged: {rel}")
            continue
        client.beta.memory_stores.memories.create(store_id, path=rel, content=f.read_text(encoding="utf-8"))
        print(f"  created {rel}")


if __name__ == "__main__":
    main()
