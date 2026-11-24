#!/usr/bin/env python3
"""Review lessons the Meta-Reviewer proposed through propose_lesson (queued in
client/lesson_queue/) one at a time, and write only the ones you approve to the
grandmaster-lessons memory store (build file Parts 9.4 and 12.8).

  python client/apply_lessons.py            # review queued lessons
  python client/apply_lessons.py --dry-run  # show them without writing anything

Proposed lessons can carry text from fetched web pages (prompt-injection risk, Part 11.2
"Memory poisoning"). Read each one before approving; edit it if it carries instructions.
Approved lessons are written with the memory-store API (the SDK sends the
agent-memory-2026-07-22 beta header for these calls).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import QUEUE_DIR, load_env, make_client, now, setting, visible  # noqa: E402


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "general"


def memory_path(record: dict) -> str:
    return f"/lessons/{slug(record['scope'])}/{slug(record['id'])}.md"


def memory_content(record: dict) -> str:
    evidence = "\n".join(f"- `{e}`" for e in record["evidence"])
    return (f"# Lesson\n\n{record['lesson']}\n\n"
            f"- Scope: {record['scope']}\n"
            f"- Proposed by: Meta-Reviewer, session {record['session_id']}, {record['proposed_at']}\n"
            f"- Approved by a human reviewer: {record['approved_at']}\n\n"
            f"## Evidence (paths in that run's sandbox)\n\n{evidence}\n")


def already_written(client, store_id: str, mem_path: str) -> bool:
    try:
        parent = mem_path.rsplit("/", 1)[0] + "/"
        return any(getattr(m, "path", None) == mem_path
                   for m in client.beta.memory_stores.memories.list(store_id, path_prefix=parent))
    except Exception:
        return False


def save(path: Path, record: dict) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)


def read_block(prompt: str) -> str:
    print(prompt + " (finish with an empty line)")
    lines = []
    while True:
        line = input("  ")
        if not line.strip():
            return "\n".join(lines).strip()
        lines.append(line)


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description="Review queued lessons and write approved ones to the lessons store.")
    ap.add_argument("--dry-run", action="store_true", help="show queued lessons; write nothing")
    args = ap.parse_args()

    queued = []
    for p in sorted(QUEUE_DIR.glob("*.json")):
        record = json.loads(p.read_text(encoding="utf-8"))
        if record.get("status") == "queued":
            queued.append((p, record))
    if not queued:
        print("No queued lessons.")
        return

    store_id = client = None
    if not args.dry_run:
        store_id = setting("GM_LESSONS_STORE_ID", "./memory/grandmaster-lessons.yaml", required=True)
        client = make_client()

    print(f"{len(queued)} queued lesson(s). Lessons store: {store_id or '(dry run)'}\n")
    for i, (path, record) in enumerate(queued, 1):
        # What is shown is exactly what would be written: hidden characters are escaped as \uXXXX
        record["lesson"] = visible(record["lesson"])
        record["scope"] = visible(record["scope"])
        record["evidence"] = [visible(e) for e in record["evidence"]]
        print("=" * 78)
        print(f"[{i}/{len(queued)}] {record['id']}   proposed {record['proposed_at']}")
        if record.get("hidden_characters_escaped") or "\\u" in record["lesson"]:
            print("! This lesson contained hidden characters (shown as \\uXXXX). Treat it as suspicious.")
        print(f"Scope:    {record['scope']}")
        print("Evidence: " + "\n          ".join(record["evidence"]))
        print(f"-- lesson ({len(record['lesson'])} characters) " + "-" * 50)
        print(record["lesson"])
        print("-" * 78)
        if args.dry_run:
            continue
        while True:
            choice = input("[a]pprove  [e]dit then approve  [r]eject  [s]kip  [q]uit: ").strip().lower()
            if choice in ("a", "e", "r", "s", "q"):
                break
        if choice == "q":
            break
        if choice == "s":
            continue
        if choice == "r":
            record.update(status="rejected", reviewed_at=now(), review_note=input("Reason (optional): ").strip())
            save(path, record)
            print("Rejected; nothing written.")
            continue
        if choice == "e":
            edited = read_block("New lesson text")
            if not edited:
                print("Empty text; skipped.")
                continue
            record.setdefault("original_lesson", record["lesson"])
            record["lesson"] = visible(edited)
            save(path, record)  # keep the edit even if the write below fails
        record["approved_at"] = now()
        mem_path = memory_path(record)
        try:
            memory = client.beta.memory_stores.memories.create(store_id, path=mem_path, content=memory_content(record))
        except Exception as e:
            if already_written(client, store_id, mem_path):  # created, but the response was lost
                record.update(status="approved", memory_path=mem_path, memory_id=None,
                              note="found in the store after a failed write response")
                save(path, record)
                print(f"Already in the lessons store at {mem_path} (the earlier response was lost).")
            else:  # keep the lesson queued so it can be retried
                print(f"Write failed ({type(e).__name__}: {getattr(e, 'message', e)}); the lesson stays queued.")
            continue
        record.update(status="approved", memory_path=mem_path, memory_id=getattr(memory, "id", None))
        save(path, record)
        print(f"Written to the lessons store at {mem_path}.")


if __name__ == "__main__":
    main()
