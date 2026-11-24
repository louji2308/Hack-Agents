#!/usr/bin/env python3
"""Grandmaster run client (build file Part 12.9).

Uploads the two run inputs, creates the session (resources, memory stores, budget, vaults),
follows the event stream, answers the three custom tools (cert_score, propose_lesson,
audit_log) and bash approval requests (decision D2), rebuilds state from past events on
reconnect, and downloads everything the agents wrote to /mnt/session/outputs/.

  python client/run.py start --event cal-hacks-13 --brief brief.md --benchmarks bench.md
  python client/run.py start ... --unattended          # outcome in initial_events, no prompts
  python client/run.py start ... --mvp --candidates c/  # MVP agent (Part 12.10 steps 1-3)
  python client/run.py resume --session sesn_...       # reattach after a disconnect or detach
  python client/run.py download --session sesn_...     # fetch /mnt/session/outputs/ only

Creating a session spends money. `start` shows the plan and asks before it creates anything
(pass --yes to skip the question). Configuration: .env (see config.example.env), falling back
to the IDs `ant apply` recorded in claude-lock.json.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402  (client/score.py)

ROOT = Path(__file__).resolve().parent.parent
CLIENT_DIR = ROOT / "client"
KEYS_DIR = CLIENT_DIR / "keys"
QUEUE_DIR = CLIENT_DIR / "lesson_queue"
RUNS_DIR = CLIENT_DIR / "runs"
RUBRIC_PATH = ROOT / "rubrics" / "level6-dossier.md"
NEVER_UPLOAD = [KEYS_DIR, QUEUE_DIR, RUNS_DIR, ROOT / "rubrics" / "hidden-checks.md", ROOT / ".env"]
MA_BETA = "managed-agents-2026-04-01"

# Kickoff texts. ATTENDED_KICKOFF is the build file's own wording (Part 12.9).
ATTENDED_KICKOFF = ("Run the Grandmaster protocol on the two uploaded files. "
                    "Stop at Checkpoint A and B for my input.")
UNATTENDED_DESCRIPTION = (
    "Run the Grandmaster protocol, unattended, on /mnt/session/uploads/hackathon_brief.md and "
    "/mnt/session/uploads/winner_benchmarks.md. Nobody will answer Checkpoints A or B: proceed with "
    "defaults and state every assumption at the top of the dossier. Deliverables: "
    "/mnt/session/outputs/dossier.md, /mnt/session/outputs/runners_up.md and the evidence pack.")
MVP_KICKOFF = ("Run the Grandmaster protocol in MVP mode on the two uploaded files. "
               "Stop at Checkpoint A for my input.")
CANDIDATES_NOTE = ("Candidate files for the Stage 7 tournament are mounted read-only at "
                   "/mnt/session/uploads/candidates/; copy them into /workspace/candidates/ first.")
UNATTENDED_NUDGE = ("This is an unattended run and nobody will reply. Continue the protocol with defaults, "
                    "state the assumption at the top of the dossier, and finish the deliverables.")
MAX_NUDGES = 3


# ============================================================================ configuration

def load_env(path: Path = ROOT / ".env") -> None:
    """Minimal KEY=VALUE reader for .env (no dependency). Existing environment variables win."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip(), v.strip().strip('"').strip("'")
        if k and v and k not in os.environ:
            os.environ[k] = v


def lock_id(resource_path: str) -> str | None:
    # One lockfile per account/workspace (`ant apply --lock-file`); GM_LOCK_FILE picks which one the client reads.
    lock = ROOT / os.environ.get("GM_LOCK_FILE", "claude-lock.json")
    if not lock.is_file():
        return None
    data = json.loads(lock.read_text(encoding="utf-8"))
    entry = data.get("resources", {}).get(resource_path)
    return entry.get("id") if entry else None


def setting(name: str, lock_path: str | None = None, default: str | None = None, required: bool = False) -> str | None:
    value = os.environ.get(name) or (lock_id(lock_path) if lock_path else None) or default
    if required and not value:
        where = f" or an entry for {lock_path} in claude-lock.json" if lock_path else ""
        raise SystemExit(f"Missing {name}: set it in .env{where}.")
    return value


def whole_cents(value: str) -> str:
    """Session budgets are whole US cents as a string with no leading zeros ("15000" = $150.00)."""
    if not re.fullmatch(r"[1-9][0-9]*", str(value)):
        raise SystemExit(f"Budget must be whole cents written as digits, for example 15000 (= $150.00); got {value!r}")
    return str(value)


def make_client():
    try:
        import anthropic
    except ImportError:
        raise SystemExit("The anthropic package is not installed. Install it with: pip install -r client/requirements.txt")
    # Credentials: ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN, or an `ant auth login` profile.
    # The SDK retries 408/409/429/5xx itself; the event loop reconnects if those retries run out.
    return anthropic.Anthropic(max_retries=4)


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def as_dict(obj) -> dict:
    """SDK models -> plain dicts, so every handler works on dicts (and is testable offline)."""
    if isinstance(obj, dict):
        return obj
    for attr, kwargs in (("to_dict", {"mode": "json"}), ("model_dump", {"mode": "json"})):
        fn = getattr(obj, attr, None)
        if fn:
            try:
                return fn(**kwargs)
            except TypeError:
                return fn()
    return dict(obj)


class JsonlLog:
    def __init__(self, path: Path):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, record: dict) -> None:
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")

    def read(self) -> list[dict]:
        if not self.path.is_file():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]


# ============================================================================ bash approvals (D2)

# Part 12.2 "Permission policy (decision D2)": approve commands that read, compute or write inside the
# sandbox work areas; deny uploads/publishing and copying credentials into files; anything else ->
# ask the operator (attended) or deny (unattended). Every decision is logged. Only calls the server's
# `auto` policy could not decide reach this function.
# B10: the 12.2 rule names /workspace and /mnt/session/outputs; read-only mounts (uploads, memory
# stores) and /tmp scratch are local too. Network and publishing stay blocked below.
ALLOWED_ROOTS = ("/workspace", "/mnt/session/outputs", "/mnt/session/uploads", "/mnt/memory", "/tmp")
HARMLESS_PATHS = re.compile(r"^/dev/(null|stdout|stderr|stdin)$|^/(usr/)?(local/)?s?bin/[\w.+-]+$")
# Code run inline (bash -c, python -c, node -e, heredocs, eval): quoted text is code, so it is checked too.
INTERPRETER = re.compile(r"\b(bash|sh|zsh|dash|ksh|python[0-9.]*|node|deno|perl|ruby|php)\b[^|;&]*?\s-[A-Za-z]*[ce]\b"
                         r"|\beval\b|\bsource\b|<<")
QUOTED = re.compile(r"'[^']*'|\"(?:\\.|[^\"\\])*\"")
# Where a command can start: line start, after ; & | ( ` $( or a prefix such as sudo, xargs, env VAR=...
CMD_POS = (r"(?:^|[;&|(`\n]\s*|\$\(\s*|\b(?:xargs|sudo|nohup|time|timeout\s+\S+|nice|stdbuf\s+\S+)\s+(?:-\S+\s+)*"
           r"|\benv\s+(?:-\S+\s+)*(?:[A-Za-z_][A-Za-z0-9_]*=\S*\s+)+)")
DENY_RULES = [(re.compile(p), reason) for p, reason in [
    (r"\bgit\b[^|;&\n]*?\spush\b", "git push uploads code"),
    (CMD_POS + r"(scp|sftp|ftp|lftp)\b", "file transfer to another host"),
    (r"\brsync\b[^|;&\n]*\s\S+:", "rsync to a remote host"),
    (r"\b(npm|pnpm|yarn)\s+publish\b|\btwine\s+upload\b|\b(poetry|flit|hatch|uv|cargo)\s+publish\b|\bgem\s+push\b"
     r"|\bdocker\s+push\b", "package or image publishing"),
    (r"\bgh\s+(release|gist|repo)\s+create\b|\bgh\s+release\s+upload\b", "publishing to GitHub"),
    (CMD_POS + r"(rclone|gsutil|azcopy)\b|\baws\s+s3\s+(cp|sync|mv)\b|\b(huggingface-cli|hf)\s+upload\b",
     "upload to cloud storage"),
    (r"\bcurl\b[^|;&\n]*(\s-X\s*(?i:post|put|patch)\b|\s--request(\s+|=)(?i:post|put|patch)\b|\s--data(-[\w-]+)?\b"
     r"|\s--form\b|\s--upload-file\b|\s--json\b|\s-[A-Za-z]*[dFT][A-Za-z]*\b)", "curl with an upload or POST/PUT flag"),
    (r"\bwget\b[^|;&\n]*--(post-data|post-file|body-data|body-file|method=(?i:post|put|patch))", "wget with an upload flag"),
    # credentials (vault values are placeholders in the sandbox, but never copy the environment anywhere)
    (r"\bprintenv\b|\benv\s*($|[|>;&)])|\benv\s+-0\b|\bexport\s+-p\b|\bdeclare\s+-x\b|\bset\s*($|[|>])",
     "dumps environment variables (credentials)"),
    (r"\$\{?[A-Za-z0-9_]*(?i:key|token|secret|passw(?:or)?d|credential)[A-Za-z0-9_]*\}?[\s\S]*((?<![0-9&])>(?!&)|\btee\b)",
     "writes a credential variable to a file"),
]]
INLINE_UPLOAD = re.compile(r"requests\.(post|put|patch)\s*\(|httpx\.(post|put|patch)\s*\(|\.(post|put|patch)\s*\(\s*f?['\"]https?://"
                           r"|urlopen\([^)]*data\s*=|method\s*[=:]\s*['\"](?i:post|put|patch)|upload_file|\.upload\s*\("
                           r"|\bsmtplib\b|\bftplib\b|\bparamiko\b")
INLINE_ENV = re.compile(r"os\.environ|os\.getenv|process\.env|\bENV\[")
INLINE_FILE_WRITE = re.compile(r"open\([^)]*['\"][wax]|\.write\(|\.write_text\(|json\.dump|(?<![0-9&])>(?!&)|\btee\b")
PROC_ENVIRON = re.compile(r"/proc/[^\s/]+/environ")
NETWORK = re.compile(CMD_POS + r"(curl|wget|ssh|nc|ncat|netcat|telnet|socat|git\s+(clone|fetch|pull|ls-remote|remote\s+add)"
                     r"|pip3?\s+install|python[0-9.]*\s+-m\s+pip\s+install|npm\s+(install|i|ci)\b|apt(-get)?\s+install)\b")
ABS_PATH = re.compile(r"(?<![\w.:/~$-])(/[A-Za-z0-9._@%+~-][^\s'\"|;&<>()`]*)")
PARENT_DIR = re.compile(r"(^|[^.\w])\.\.([^.\w]|$)")
HOME_DIR = re.compile(r"\$\{?HOME\b|(^|[\s=:'\"])~(/|$|\s)")
BARE_ROOT = re.compile(r"(^|[\s='\"])/($|[\s;&|)'\"])")


def bash_policy(command: str) -> tuple[str, str]:
    """Return ("allow" | "deny" | "escalate", reason)."""
    cmd = command or ""
    inline_code = bool(INTERPRETER.search(cmd))
    text = cmd if inline_code else QUOTED.sub("''", cmd)  # quoted arguments to grep etc. are data, not commands
    for pattern, reason in DENY_RULES:
        if pattern.search(text):
            return "deny", reason
    if PROC_ENVIRON.search(cmd):
        return "deny", "reads the process environment (credentials)"
    if inline_code and INLINE_UPLOAD.search(cmd):
        return "deny", "inline code that sends data out (upload/POST)"
    if inline_code and INLINE_ENV.search(cmd) and INLINE_FILE_WRITE.search(cmd):
        return "deny", "inline code that writes environment variables (credentials) to a file"
    if NETWORK.search(text):
        return "escalate", "network command (not read/compute/write inside the sandbox work areas)"
    if PARENT_DIR.search(cmd):
        return "escalate", "relative path that may leave the work areas ('..')"
    if HOME_DIR.search(cmd):
        return "escalate", "touches the home directory"
    if BARE_ROOT.search(cmd):
        return "escalate", "touches the filesystem root '/'"
    outside = [p for p in ABS_PATH.findall(cmd)
               if not HARMLESS_PATHS.match(p)
               and not any(p == r or p.startswith(r + "/") for r in ALLOWED_ROOTS)]
    if outside:
        return "escalate", "touches paths outside the sandbox work areas: " + ", ".join(sorted(set(outside))[:5])
    return "allow", "reads, computes or writes inside the sandbox work areas (/workspace, outputs, uploads, memory, /tmp)"


# ============================================================================ audit_log (D8)

SEAT_ALIASES = {  # seat codes and file stems -> agent display names (normalized)
    "S1": "bottleneck-mathematician", "S2": "paper-to-proof-translator", "paper-translator": "paper-to-proof-translator",
    "S3": "mechanism-importer", "S4": "domain-insider", "S5": "reverse-engineer", "S6": "prior-art-hunter",
    "S7": "red-team-bench", "S8": "judge-simulator", "S9": "48-hour-realist", "S10": "glue-master",
    "S11": "demo-engineer", "S12": "kill-scope-commander", "S13": "evidence-auditor", "S14": "principal-engineer",
    "P1": "grandmaster-orchestrator", "orchestrator": "grandmaster-orchestrator", "P2": "meta-reviewer",
    "U1": "cold-reader",
}
URL_HOST = re.compile(r"https?://([A-Za-z0-9.-]+)")
LIST_CAP = 300


def norm_agent(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(name or "").lower()).strip("-")


def agent_matches(query: str, agent_name: str) -> bool:
    if not query or query.strip().lower() == "all":
        return True
    q = SEAT_ALIASES.get(query.strip().upper(), SEAT_ALIASES.get(norm_agent(query), norm_agent(query)))
    return bool(q) and q in norm_agent(agent_name)


def _path_of(inp: dict) -> str | None:
    for key in ("file_path", "path", "filepath", "filename", "notebook_path"):
        if isinstance(inp.get(key), str) and inp[key]:
            return inp[key]
    return None


def _host(url) -> str | None:
    m = URL_HOST.match(str(url or ""))
    return m.group(1).lower() if m else None


def _capped(values) -> dict:
    items = sorted(values)
    return {"items": items[:LIST_CAP], "truncated": len(items) > LIST_CAP} if len(items) > LIST_CAP else items


def summarize_thread(events: list[dict]) -> dict:
    """Paths read/written, hosts fetched or searched, and tool-call counts. Never file contents."""
    reads, writes, searched, bash_paths, fetched, search_hosts = set(), set(), set(), set(), set(), set()
    counts, denied, unparsed = Counter(), 0, 0
    search_ids, last_search = set(), None
    for ev in events:
        etype = ev.get("type")
        if etype in ("agent.tool_use", "agent.mcp_tool_use"):
            name = ev.get("name") or "?"
            counts[name] += 1
            ran = ev.get("evaluated_permission") != "deny"
            denied += 0 if ran else 1
            inp = ev.get("input") if isinstance(ev.get("input"), dict) else {}
            path = _path_of(inp)
            if name == "read":
                if path and ran:
                    reads.add(path)
                unparsed += 0 if path else 1
            elif name in ("write", "edit"):
                if path and ran:
                    writes.add(path)
                unparsed += 0 if path else 1
            elif name in ("glob", "grep"):
                if ran:
                    searched.add(path or "(working directory)")
            elif name == "web_fetch":
                host = _host(inp.get("url"))
                if host and ran:
                    fetched.add(host)
                unparsed += 0 if host else 1
            elif name == "web_search":
                search_ids.add(ev.get("id"))
                last_search = ev.get("id")
            elif name == "bash" and ran:
                bash_paths.update(ABS_PATH.findall(str(inp.get("command", ""))))
        elif etype == "agent.custom_tool_use":
            counts["custom:" + str(ev.get("name"))] += 1
        elif etype == "agent.tool_result":
            tool_use_id = ev.get("tool_use_id") or last_search
            if tool_use_id in search_ids:
                for h in URL_HOST.findall(json.dumps(ev.get("content"), default=str)):
                    search_hosts.add(h.lower())
    return {
        "files_read": _capped(reads), "files_written": _capped(writes), "paths_searched": _capped(searched),
        "paths_in_bash_commands": _capped(bash_paths),
        "hosts_fetched": _capped(fetched), "hosts_in_search_results": _capped(search_hosts),
        "tool_calls": dict(sorted(counts.items())), "calls_denied": denied, "inputs_not_parsed": unparsed,
    }


class ThreadAudit:
    """Per-thread event log kept by the client (client/runs/<session>/threads/<thread>.jsonl).
    Child-thread activity is not on the session stream, so threads are read from the API on demand."""

    def __init__(self, client, session_id: str, state_dir: Path, run_names: dict):
        self.client, self.session_id, self.dir, self.run_names = client, session_id, state_dir / "threads", run_names
        self.dir.mkdir(parents=True, exist_ok=True)

    def threads(self) -> list[dict]:
        return [as_dict(t) for t in self.client.beta.sessions.threads.list(self.session_id)]

    def events(self, thread_id: str) -> list[dict]:
        log = JsonlLog(self.dir / f"{re.sub(r'[^A-Za-z0-9_-]', '_', thread_id)}.jsonl")
        known = log.read()
        seen = {e.get("id") for e in known}
        for raw in self.client.beta.sessions.threads.events.list(thread_id, session_id=self.session_id):
            ev = as_dict(raw)
            if ev.get("id") not in seen:
                seen.add(ev.get("id"))
                known.append(ev)
                log.append(ev)
        return known

    def audit(self, agent: str, thread_id: str | None = None, stage: str | None = None) -> dict:
        out = []
        for t in self.threads():
            agent_info = t.get("agent") or {}
            name = agent_info.get("name") or agent_info.get("type") or "?"
            if thread_id and t.get("id") != thread_id:
                continue
            if not thread_id and not agent_matches(agent, name):
                continue
            run_id = t.get("workflow_run_id")
            run_name = self.run_names.get(run_id, "") if run_id else ""
            entry = {"thread_id": t.get("id"), "agent": name, "status": t.get("status"),
                     "workflow_run_id": run_id, "workflow_run_name": run_name or None,
                     "primary": t.get("parent_thread_id") is None}
            if stage:
                if run_id:
                    if stage.lower() not in run_name.lower():
                        continue
                else:
                    entry["stage_filter"] = "not applied: only workflow-run threads carry a run name"
            entry.update(summarize_thread(self.events(t["id"])))
            out.append(entry)
        return {"threads": out, "thread_count": len(out),
                "note": ("Paths, hosts and counts only; no file contents. paths_in_bash_commands lists absolute "
                         "paths that appear in bash commands; reads made by scripts cannot be attributed exactly.")}


# ============================================================================ custom tools

# Control characters, bidi overrides and zero-width characters can hide text from a reviewer
# (e.g. "<instruction>\r<benign text>" prints as the benign text). They are shown as \uXXXX.
_INVISIBLE = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f​-‏‪-‮⁠-⁤⁦-⁩﻿]")


def visible(text: str) -> str:
    return _INVISIBLE.sub(lambda m: f"\\u{ord(m.group()):04x}", text)


def queue_lesson(event: dict, session_id: str) -> str:
    """propose_lesson: append to client/lesson_queue/ for human review (client/apply_lessons.py)."""
    inp = event.get("input") or {}
    lesson, evidence, scope = inp.get("lesson"), inp.get("evidence"), inp.get("scope")
    if not isinstance(lesson, str) or not lesson.strip():
        return "ERROR: lesson must be a non-empty string"
    if not isinstance(evidence, list) or not evidence or not all(isinstance(e, str) for e in evidence):
        return "ERROR: evidence must be a non-empty list of paths"
    if not isinstance(scope, str) or not scope.strip():
        return "ERROR: scope must be a non-empty string"
    if len(lesson) > 4000 or len(evidence) > 50 or len(scope) > 300 or any(len(e) > 500 for e in evidence):
        return "ERROR: too long (lesson <= 4000 chars, <= 50 evidence paths of <= 500 chars, scope <= 300 chars)"
    QUEUE_DIR.mkdir(parents=True, exist_ok=True)
    lesson_id = f"{session_id}_{event['id']}"
    path = QUEUE_DIR / f"{re.sub(r'[^A-Za-z0-9_-]', '_', lesson_id)}.json"
    if not path.exists():  # idempotent: the same tool call is queued once, even after a reconnect
        shown = visible(lesson.strip())
        record = {"id": lesson_id, "status": "queued", "session_id": session_id,
                  "session_thread_id": event.get("session_thread_id"), "proposed_at": now(),
                  "lesson": shown, "evidence": [visible(e) for e in evidence], "scope": visible(scope.strip()),
                  "hidden_characters_escaped": shown != lesson.strip()}
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
        tmp.replace(path)
    return (f"Queued for human review as {lesson_id}. It is not in the lessons store until a reviewer "
            "approves it.")


# ============================================================================ the runner

class Runner:
    def __init__(self, client, session_id: str, attended: bool, rubric_file_id: str | None,
                 max_iterations: int, run_meta: dict):
        self.client, self.sid, self.attended = client, session_id, attended
        self.rubric_file_id, self.max_iterations = rubric_file_id, max_iterations
        self.state_dir = RUNS_DIR / session_id
        self.meta = run_meta
        self.events_log = JsonlLog(self.state_dir / "events.jsonl")
        self.approvals = JsonlLog(self.state_dir / "approvals.jsonl")
        self.seen: set[str] = set()
        self.answered: set[str] = set()      # custom_tool_use / tool_use ids already answered
        self.open_runs: dict[str, str] = {}  # workflow_run_id -> name
        self.run_names: dict[str, str] = {}
        self.outcome_active = False
        self.nudges = 0
        self.audit = ThreadAudit(client, session_id, self.state_dir, self.run_names)

    # ---------------------------------------------------------------- helpers
    def save_meta(self) -> None:
        (self.state_dir / "run.json").write_text(json.dumps(self.meta, indent=2), encoding="utf-8")

    def send(self, events: list[dict]) -> bool:
        import anthropic
        try:
            self.client.beta.sessions.events.send(session_id=self.sid, events=events)
            return True
        except anthropic.BadRequestError as e:  # e.g. a reply that arrives after its thread was archived
            print(f"  ! server refused {events[0]['type']}: {getattr(e, 'message', e)}")
            return False

    def outcome_event(self, description: str) -> dict:
        return outcome_event(self.rubric_file_id, self.max_iterations, description)

    def cert_score(self, inp: dict) -> dict:
        """One scored attempt per (action, seat, test) per session: repeated calls get the first result,
        so answers cannot be probed one item at a time to rebuild a key (Part 8.2)."""
        path = self.state_dir / "cert_attempts.json"
        attempts = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        test = f"{inp.get('action')}|{score.seat_code(inp.get('seat', ''))}|{inp.get('test_id', '')}"
        if test in attempts:
            return {**attempts[test], "note": "Already scored in this session (one attempt per test); "
                                             "this is the first attempt's result."}
        out = score.score_cert(inp.get("action"), inp.get("seat", ""), inp.get("test_id", ""),
                               inp.get("answers", ""), KEYS_DIR)
        if "error" not in out:  # a malformed attempt returns no metrics and does not use up the attempt
            attempts[test] = out
            path.write_text(json.dumps(attempts, indent=2), encoding="utf-8")
            ledger = JsonlLog(RUNS_DIR / "cert_ledger.jsonl")
            if any(r.get("test") == test and r.get("session") != self.sid for r in ledger.read()):
                print(f"  ! {test} was already answered in an earlier session: its answers may be known now; "
                      "consider a fresh gauntlet or held-out set")
            ledger.append({"ts": now(), "session": self.sid, "test": test})
        return out

    # ---------------------------------------------------------------- answering
    def answer_custom_tool(self, ev: dict) -> None:
        name, inp = ev.get("name"), ev.get("input") or {}
        is_error = False
        try:
            if name == "cert_score":
                out = self.cert_score(inp)
                is_error, text = "error" in out, json.dumps(out)
            elif name == "propose_lesson":
                text = queue_lesson(ev, self.sid)
                is_error = text.startswith("ERROR")
            elif name == "audit_log":
                out = self.audit.audit(inp.get("agent", "all"), inp.get("thread_id"), inp.get("stage"))
                text = json.dumps(out)
            else:
                is_error, text = True, f"Unknown custom tool '{name}'."
        except Exception as e:  # never leak key contents or local paths in error text
            is_error, text = True, f"The client failed while running {name} ({type(e).__name__})."
        print(f"  [{name}] answered{' (error)' if is_error else ''}")
        if self.send([{"type": "user.custom_tool_result", "custom_tool_use_id": ev["id"],
                       "content": [{"type": "text", "text": text}], "is_error": is_error}]):
            self.answered.add(ev["id"])

    def answer_confirmation(self, ev: dict) -> None:
        tool = ev.get("name") or "?"
        inp = ev.get("input") if isinstance(ev.get("input"), dict) else {}
        command = str(inp.get("command", "")) if tool == "bash" else json.dumps(inp)[:2000]
        decision, reason = bash_policy(command) if tool == "bash" else ("escalate", f"{tool} call needs approval")
        decided_by = "policy"
        if decision == "escalate":
            if self.attended:
                print(f"\n  ? Approval needed ({tool}, thread {ev.get('session_thread_id') or 'primary'}): {reason}")
                print("    " + command[:2000].replace("\n", "\n    "))
                try:
                    answer = input("    Allow this call? [y/N] ").strip().lower()
                except EOFError:  # no keyboard attached: deny, as an unattended run would
                    answer = ""
                decision, decided_by = ("allow" if answer in ("y", "yes") else "deny"), "operator"
            else:
                decision = "deny"
        event = {"type": "user.tool_confirmation", "tool_use_id": ev["id"], "result": decision}
        if decision == "deny":
            event["deny_message"] = (
                f"Denied by the operator. Reason flagged: {reason}." if decided_by == "operator" else
                f"Denied by the client policy (decision D2): {reason}. Keep work inside /workspace or "
                "/mnt/session/outputs, and do not upload, publish, or copy credentials into files.")
        self.approvals.append({"ts": now(), "event_id": ev["id"], "thread": ev.get("session_thread_id"),
                               "tool": tool, "command": command, "decision": decision, "reason": reason,
                               "decided_by": decided_by, "mode": "attended" if self.attended else "unattended"})
        print(f"  [approval] {tool}: {decision} ({decided_by}: {reason})")
        if self.send([event]):
            self.answered.add(ev["id"])

    # ---------------------------------------------------------------- event handling
    def track(self, ev: dict) -> None:
        """State that must be rebuilt from history on reconnect."""
        t = ev.get("type")
        if t == "workflow_run.created":
            self.open_runs[ev["workflow_run_id"]] = ev.get("name", "")
            self.run_names[ev["workflow_run_id"]] = ev.get("name", "")
        elif t == "workflow_run.status_ended":
            self.open_runs.pop(ev.get("workflow_run_id"), None)
        elif t == "user.define_outcome":
            self.outcome_active = True
        elif t == "span.outcome_evaluation_end" and ev.get("result") in (
                "satisfied", "failed", "max_iterations_reached", "interrupted"):
            self.outcome_active = False
        elif t == "user.custom_tool_result":
            self.answered.add(ev.get("custom_tool_use_id"))
        elif t == "user.tool_confirmation":
            self.answered.add(ev.get("tool_use_id"))

    def needs_answer(self, ev: dict) -> bool:
        t = ev.get("type")
        if ev.get("id") in self.answered:
            return False
        return t == "agent.custom_tool_use" or (
            t in ("agent.tool_use", "agent.mcp_tool_use") and ev.get("evaluated_permission") == "ask")

    def show(self, ev: dict) -> None:
        t = ev.get("type")
        thread = ev.get("session_thread_id")
        if t == "agent.message" and not thread:
            for block in ev.get("content") or []:
                if block.get("type") == "text":
                    print(block.get("text", ""), end="", flush=True)
            print()
        elif t == "workflow_run.created":
            print(f"\n[run started] {ev.get('name')} ({ev.get('workflow_run_id')})")
        elif t == "workflow_run.phase_started":
            print(f"  [phase] {ev.get('workflow_run_phase_id')}")
        elif t == "workflow_run.status_ended":
            print(f"[run ended] {self.run_names.get(ev.get('workflow_run_id'), ev.get('workflow_run_id'))}: "
                  f"{(ev.get('result') or {}).get('type')}")
        elif t == "workflow_run.error":
            print(f"[run error] {ev.get('error')}")
        elif t == "session.thread_created":
            print(f"  [thread] {ev.get('agent_name') or ev.get('session_thread_id')} started")
        elif t == "agent.tool_use" and ev.get("evaluated_permission") == "deny":
            print(f"  [server denied] {ev.get('name')} ({(ev.get('evaluation') or {}).get('evaluated_permission', {}).get('reason_code')})")
        elif t == "span.outcome_evaluation_end":
            print(f"\n[outcome] {ev.get('result')}: {str(ev.get('explanation', ''))[:500]}")
        elif t == "session.usage":
            cost = ev.get("list_cost") or (ev.get("usage") or {}).get("list_cost")
            if cost is not None:
                print(f"  [usage] list cost so far: {cost}")
        elif t == "session.error":
            print(f"[session error] {ev.get('error')}")

    def handle(self, ev: dict) -> str | None:
        """Process one new event. Returns a stop verdict or None."""
        self.seen.add(ev.get("id"))
        self.events_log.append(ev)
        self.track(ev)
        self.show(ev)
        if self.needs_answer(ev):
            if ev["type"] == "agent.custom_tool_use":
                self.answer_custom_tool(ev)
            else:
                self.answer_confirmation(ev)
        return self.on_status(ev)

    def on_status(self, ev: dict) -> str | None:
        t = ev.get("type")
        if t == "session.status_terminated":
            print("\n[session terminated]")
            return "stopped"
        if t != "session.status_idle":
            return None
        reason = (ev.get("stop_reason") or {}).get("type")
        if reason == "requires_action":
            return None  # each waiting call is answered when its own event arrives
        if reason == "end_turn":
            if self.open_runs:
                return None  # Part 12.9: not done while a workflow run is open
            return self.turn_ended()
        if reason == "budget_reached":
            print("\n[budget reached] The session paused at its budget. Raise or remove the budget "
                  "(Console or API), then run `resume`. Runs stay paused until then.")
            return "stopped"
        if reason == "retries_exhausted":
            print("\n[session idle: retries_exhausted] The lead's turn failed; read the session.error in the Console.")
            if self.open_runs:  # workflow-runs docs: a run may still work, and the server can start a new turn itself
                print("  A workflow run is still open, so the client keeps following (and answering its threads).")
                return None
            if self.attended:
                print("  Fix the cause, then reply to continue (or /detach).")
                return self.turn_ended()
        print(f"\n[session idle: {reason}] See the session in the Console; `resume` reattaches.")
        return "stopped"

    def queued_messages(self) -> int:
        """user.message events not yet processed (processed_at is null while queued). A turn can end while
        a message we sent is still waiting; the lead reads it next, so the work is not done."""
        try:
            return sum(1 for e in self.client.beta.sessions.events.list(self.sid, types=["user.message"])
                       if as_dict(e).get("type") == "user.message" and not as_dict(e).get("processed_at"))
        except Exception:
            return 0

    def turn_ended(self) -> str | None:
        if self.queued_messages():
            print("\n[turn ended, but a message to the lead is still queued; keep following]")
            return None
        if not self.attended:
            if self.outcome_active and self.nudges < MAX_NUDGES:
                self.nudges += 1
                print(f"\n[unattended] the lead stopped before the outcome finished; nudge {self.nudges}/{MAX_NUDGES}")
                sent = self.send([{"type": "user.message", "content": [{"type": "text", "text": UNATTENDED_NUDGE}]}])
                return None if sent else "stopped"
            return "done"
        print("\n--- The lead is waiting for you (checkpoint or question). ---")
        print("Type a reply (finish with an empty line), or a command:")
        print("  /outcome  send the Level-6 rubric as user.define_outcome (Checkpoint B)")
        print("  /done     download outputs and exit      /detach  exit; reattach later with `resume`")
        while True:
            reply = self.prompt_reply()
            if reply in ("/done", "/detach"):
                return "done" if reply == "/done" else "detached"
            if reply == "/outcome":
                if self.meta.get("mvp"):
                    print("  The MVP stops before Stage 9, so the Level-6 dossier rubric does not apply. Not sent.")
                    continue
                if not self.rubric_file_id:
                    print("  No rubric file ID for this session (set GM_RUBRIC_FILE_ID). Not sent.")
                    continue
                if self.outcome_active:
                    print("  An outcome is already active (one at a time). Not sent.")
                    continue
                event = self.outcome_event("Finalize the Level-6 Dossier for this run and satisfy the rubric.")
            else:
                event = {"type": "user.message", "content": [{"type": "text", "text": reply}]}
            if self.send([event]):
                return None
            print("  The server refused it (see above). Try again, or /detach.")

    @staticmethod
    def prompt_reply() -> str:
        lines = []
        while True:
            try:
                line = input("> " if not lines else "  ")
            except EOFError:  # no keyboard attached: detach; the session keeps its state for `resume`
                print("\n[no terminal input available; detaching]")
                return "/detach"
            if not lines and line.strip() in ("/outcome", "/done", "/detach"):
                return line.strip()
            if not line.strip():
                if lines:
                    return "\n".join(lines)
                continue
            lines.append(line)

    # ---------------------------------------------------------------- stream loop with lossless reconnect
    def follow(self, kickoff: list[dict] | None = None) -> str:
        import anthropic
        attempts = 0
        while True:
            try:
                with self.client.beta.sessions.events.stream(session_id=self.sid) as stream:
                    # The stream is open and buffering; read history first (the stream does not replay).
                    history = [as_dict(e) for e in self.client.beta.sessions.events.list(self.sid)]
                    last_status = None
                    caught_up = 0
                    for ev in history:
                        if ev.get("id") in self.seen:
                            continue
                        caught_up += 1
                        self.seen.add(ev.get("id"))
                        self.events_log.append(ev)
                        self.track(ev)
                        if ev.get("type") in ("session.status_idle", "session.status_terminated", "session.status_running"):
                            last_status = ev
                    if caught_up:
                        print(f"[caught up on {caught_up} past events; {len(self.open_runs)} workflow run(s) open]")
                    for ev in history:  # answer calls that were still waiting when we (re)connected
                        if self.needs_answer(ev):
                            (self.answer_custom_tool if ev["type"] == "agent.custom_tool_use" else self.answer_confirmation)(ev)
                    if kickoff:
                        self.send(kickoff)
                        kickoff = None
                        self.meta["kickoff_sent"] = True
                        self.save_meta()
                    elif last_status is not None:
                        verdict = self.on_status(last_status)
                        if verdict:
                            return verdict
                    attempts = 0
                    for raw in stream:
                        ev = as_dict(raw)
                        if ev.get("id") in self.seen:
                            continue
                        verdict = self.handle(ev)
                        if verdict:
                            return verdict
                print("\n[stream closed by the server; reconnecting]")
            except KeyboardInterrupt:
                print("\n[detached] The session keeps running. Reattach with: "
                      f"python client/run.py resume --session {self.sid}")
                return "detached"
            except Exception as e:  # transient errors: reconnect and rebuild from history (replay re-answers)
                status = getattr(e, "status_code", None) or 0
                transient = isinstance(e, (anthropic.APIConnectionError, OSError)) or \
                    (isinstance(e, getattr(anthropic, "APIStatusError", ())) and (status in (408, 409, 429) or status >= 500)) or \
                    type(e).__module__.split(".")[0] in ("httpx", "httpcore", "httpx2")
                if not transient:
                    raise
                attempts += 1
                if attempts > 12:
                    print(f"\n[giving up after {attempts - 1} reconnects] Reattach later with `resume`.")
                    return "detached"
                wait = min(30, 2 ** attempts)
                print(f"\n[connection lost: {type(e).__name__}; reconnecting in {wait}s]")
                time.sleep(wait)


def outcome_event(rubric_file_id: str, max_iterations: int, description: str) -> dict:
    return {"type": "user.define_outcome", "description": description,
            "rubric": {"type": "file", "file_id": rubric_file_id}, "max_iterations": max_iterations}


# ============================================================================ files

def upload(client, path: Path) -> str:
    path = path.resolve()
    for blocked in NEVER_UPLOAD:
        blocked = blocked.resolve()
        if path == blocked or blocked in path.parents:
            raise SystemExit(f"Refusing to upload {path}: keys, lessons, run logs, hidden checks and .env never leave this machine.")
    if not path.is_file():
        raise SystemExit(f"File not found: {path}")
    uploaded = client.files.upload(file=path)
    print(f"  uploaded {path.name} -> {uploaded.id}")
    return uploaded.id


def download_outputs(client, session_id: str, out_dir: Path | None = None) -> list[Path]:
    """Download every file the session wrote to /mnt/session/outputs/ (Files API, scope_id = session)."""
    out_dir = out_dir or (RUNS_DIR / session_id / "outputs")
    out_dir.mkdir(parents=True, exist_ok=True)
    files = []
    for attempt in range(5):  # outputs can appear a few seconds after the session goes idle
        files = list(client.beta.files.list(scope_id=session_id, betas=[MA_BETA]))
        if files:
            break
        time.sleep(3)
    saved, used = [], set()
    for f in files:
        name = Path(str(getattr(f, "filename", "") or f.id)).name or f.id
        if name in used:
            name = f"{Path(name).stem}_{f.id}{Path(name).suffix}"
        used.add(name)
        client.files.download(f.id).write_to_file(out_dir / name)
        saved.append(out_dir / name)
        print(f"  downloaded {name}")
    if not saved:
        print("  no output files found yet; try `download` again in a minute")
    return saved


# ============================================================================ commands

PRIOR_NOTE = ("A previous session's work is mounted at /mnt/session/uploads/prior/prior_state.tar.gz. Before new work, "
              "restore it with `tar -xzf /mnt/session/uploads/prior/prior_state.tar.gz -C /workspace`, then run the session "
              "start protocol on it (verify, repair, do not redo verified work).")


def kickoff_text(meta: dict) -> str:
    text = MVP_KICKOFF if meta.get("mvp") else ATTENDED_KICKOFF
    if meta.get("candidates"):
        text += " " + CANDIDATES_NOTE
    if meta.get("prior"):
        text += " " + PRIOR_NOTE
    if meta.get("note"):
        text += "\n\nOperator's plan for this session: " + meta["note"]
    return text


def pack_prior(folder: Path) -> Path:
    """tar.gz of a prior session's exported /workspace files (paths relative to /workspace)."""
    import tarfile
    import tempfile
    folder = folder.resolve()
    for blocked in NEVER_UPLOAD:
        if folder == blocked.resolve() or blocked.resolve() in folder.parents:
            raise SystemExit(f"Refusing to upload {folder}: keys, lessons, run logs and .env never leave this machine.")
    if not folder.is_dir():
        raise SystemExit(f"Not a folder: {folder}")
    out = Path(tempfile.mkdtemp(prefix="gm-prior-")) / "prior_state.tar.gz"
    with tarfile.open(out, "w:gz") as tar:
        for f in sorted(folder.rglob("*")):
            if f.is_file():
                tar.add(f, arcname=f.relative_to(folder).as_posix())
    return out


def cmd_start(args) -> None:
    budget = whole_cents(args.budget_cents or setting("GM_BUDGET_CENTS", default="15000"))
    max_iter = int(args.max_iterations or setting("GM_MAX_ITERATIONS", default="3"))
    if not 1 <= max_iter <= 20:
        raise SystemExit("max iterations must be between 1 and 20")
    if args.mvp:
        orchestrator = setting("GM_ORCHESTRATOR_MVP_ID", "./agents/orchestrator-mvp.md", required=True)
    else:
        orchestrator = setting("GM_ORCHESTRATOR_ID", "./agents/orchestrator.md", required=True)
    environment = setting("GM_ENVIRONMENT_ID", "./environment.yaml", required=True)
    corpus = setting("GM_CORPUS_STORE_ID", "./memory/grandmaster-corpus.yaml", required=True)
    lessons = setting("GM_LESSONS_STORE_ID", "./memory/grandmaster-lessons.yaml", required=True)
    run_store = args.run_store_id or setting("GM_RUN_STORE_ID")
    vaults = [v.strip() for v in (args.vault_ids or setting("GM_VAULT_IDS", default="") or "").split(",") if v.strip()]
    rubric_id = setting("GM_RUBRIC_FILE_ID")
    # the MVP stops before Stage 9, and --no-outcome runs (staged sessions) do not reach it either
    needs_rubric = not args.mvp and not args.no_outcome
    if not run_store and not args.create_run_store:
        raise SystemExit("Missing the run-<event> memory store: set GM_RUN_STORE_ID, pass --run-store-id, "
                         "or pass --create-run-store.")
    candidates = []
    if args.candidates:
        folder = Path(args.candidates)
        if folder.is_dir():
            candidates = sorted(f for f in folder.iterdir() if f.is_file() and f.suffix in (".json", ".md"))
        if not candidates:
            raise SystemExit(f"No .json or .md candidate files found in {folder}")

    mode = "unattended" if args.unattended else "attended"
    print("Plan:")
    print(f"  event {args.event}   {'MVP   ' if args.mvp else ''}mode {mode}   budget ${int(budget) / 100:,.2f}"
          + ("" if args.mvp else f"   outcome iterations {max_iter}"))
    print(f"  upload {args.brief} and {args.benchmarks}"
          + ("" if rubric_id or not needs_rubric else f" and {RUBRIC_PATH.name}"))
    if candidates:
        print(f"  upload {len(candidates)} candidate file(s), mounted at /mnt/session/uploads/candidates/")
    prior_archive = pack_prior(Path(args.prior)) if args.prior else None
    if prior_archive:
        print(f"  upload prior work from {args.prior} ({prior_archive.stat().st_size // 1024} kB), restored into /workspace")
    if args.note:
        print(f"  operator's plan: {args.note[:200]}{'...' if len(args.note) > 200 else ''}")
    if not run_store:
        print(f"  create memory store 'run-{args.event}'")
    print(f"  create a session of {orchestrator} in {environment}" + (f" with vaults {vaults}" if vaults else ""))
    if not args.yes and input("This creates resources and spends money. Continue? [y/N] ").strip().lower() not in ("y", "yes"):
        raise SystemExit("Cancelled; nothing was created.")

    client = make_client()
    if not run_store:
        store = client.beta.memory_stores.create(
            name=f"run-{args.event}",
            description=f"State snapshots of the Grandmaster run for {args.event}, for cross-session resumption.")
        run_store = store.id
        print(f"  created memory store {run_store}  (add GM_RUN_STORE_ID={run_store} to .env to reuse it)")
    brief_id = upload(client, Path(args.brief))
    bench_id = upload(client, Path(args.benchmarks))
    if needs_rubric and not rubric_id:
        rubric_id = upload(client, RUBRIC_PATH)
        print(f"  (add GM_RUBRIC_FILE_ID={rubric_id} to .env so the rubric is uploaded only once)")

    resources = [
        {"type": "file", "file_id": brief_id, "mount_path": "/hackathon_brief.md"},
        {"type": "file", "file_id": bench_id, "mount_path": "/winner_benchmarks.md"},
        {"type": "memory_store", "memory_store_id": corpus, "access": "read_only",
         "instructions": "Cross-event corpus. Reference only."},
        {"type": "memory_store", "memory_store_id": lessons, "access": "read_only",
         "instructions": "Lessons from past runs. Read at Stage 0."},
        {"type": "memory_store", "memory_store_id": run_store, "access": "read_write",
         "instructions": "This event's state snapshots for resumption."},
    ]
    for f in candidates:  # files mount only under /mnt/session/uploads/; the lead copies them to /workspace/candidates/
        resources.append({"type": "file", "file_id": upload(client, f), "mount_path": f"/candidates/{f.name}"})
    if prior_archive:
        resources.append({"type": "file", "file_id": upload(client, prior_archive), "mount_path": "/prior/prior_state.tar.gz"})
    kwargs = dict(agent=orchestrator, environment_id=environment, title=f"Grandmaster run - {args.event}",
                  budget={"type": "limit", "max_list_cost": {"amount": budget, "currency": "USD"}},
                  resources=resources)
    if vaults:
        kwargs["vault_ids"] = vaults
    meta = {"event": args.event, "mode": mode, "mvp": bool(args.mvp), "candidates": len(candidates),
            "prior": bool(prior_archive), "note": args.note or "", "no_outcome": bool(args.no_outcome),
            "created_at": now(), "budget_cents": budget, "max_iterations": max_iter, "rubric_file_id": rubric_id,
            "brief_file_id": brief_id, "benchmarks_file_id": bench_id, "run_store_id": run_store,
            "kickoff_sent": bool(args.unattended)}
    if args.unattended:
        if args.mvp or args.no_outcome:  # no outcome: start with the kickoff message itself
            text = kickoff_text(meta) + "\n\n" + UNATTENDED_NUDGE
            kwargs["initial_events"] = [{"type": "user.message", "content": [{"type": "text", "text": text}]}]
        else:  # Part 12.9: the outcome goes in initial_events and the agent starts immediately
            desc = UNATTENDED_DESCRIPTION + (" " + CANDIDATES_NOTE if candidates else "")
            desc += (" " + PRIOR_NOTE if prior_archive else "") + (" Operator's plan: " + args.note if args.note else "")
            kwargs["initial_events"] = [outcome_event(rubric_id, max_iter, desc)]
    session = client.beta.sessions.create(**kwargs)
    meta["session_id"] = session.id
    slug = setting("GM_WORKSPACE_SLUG", default="default")
    print(f"\nSession {session.id}\nWatch it live: https://platform.claude.com/workspaces/{slug}/sessions/{session.id}\n")

    runner = Runner(client, session.id, not args.unattended, rubric_id, max_iter, meta)
    runner.save_meta()
    kickoff = None if args.unattended else [
        {"type": "user.message", "content": [{"type": "text", "text": kickoff_text(meta)}]}]
    finish(client, runner, runner.follow(kickoff))


def cmd_resume(args) -> None:
    client = make_client()
    meta_path = RUNS_DIR / args.session / "run.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {"session_id": args.session}
    attended = False if args.unattended else meta.get("mode", "attended") == "attended"
    rubric_id = meta.get("rubric_file_id") or setting("GM_RUBRIC_FILE_ID")
    max_iter = int(getattr(args, "max_iterations", None) or meta.get("max_iterations") or setting("GM_MAX_ITERATIONS", default="3"))
    if not 1 <= max_iter <= 20:
        raise SystemExit("max iterations must be between 1 and 20")
    runner = Runner(client, args.session, attended, rubric_id, max_iter, meta)
    runner.state_dir.mkdir(parents=True, exist_ok=True)
    kickoff = None
    if attended and not meta.get("kickoff_sent", True):
        kickoff = [{"type": "user.message", "content": [{"type": "text", "text": kickoff_text(meta)}]}]
    if args.message:  # steering (Part 7.11): the lead treats it as a contract change and logs it
        kickoff = (kickoff or []) + [{"type": "user.message", "content": [{"type": "text", "text": args.message}]}]
    if args.outcome:  # Stage 9 grading (Part 7.8): send the Level-6 dossier rubric as the session's outcome
        if not runner.rubric_file_id:
            runner.rubric_file_id = upload(client, RUBRIC_PATH)
            meta["rubric_file_id"] = runner.rubric_file_id
            runner.save_meta()
        kickoff = (kickoff or []) + [runner.outcome_event(
            "Finalize the Level-6 Dossier at /mnt/session/outputs/dossier.md (plus runners_up.md and the evidence pack) "
            "and satisfy the rubric.")]
    if args.budget_cents:  # budgets docs: an accepted update resumes the work the budget paused
        new_cap = whole_cents(args.budget_cents)
        used = (as_dict(client.beta.sessions.retrieve(args.session)).get("usage") or {}).get("list_cost") or {}
        used_cents = int(used.get("amount", "0") or 0)
        if int(new_cap) <= used_cents:
            raise SystemExit(f"The new budget must be above the {used_cents} cents already used.")
        if not args.yes and input(f"Raise the budget to ${int(new_cap) / 100:,.2f} (used so far ${used_cents / 100:,.2f})? "
                                  "This spends money. [y/N] ").strip().lower() not in ("y", "yes"):
            raise SystemExit("Cancelled; the budget was not changed.")
        client.beta.sessions.update(args.session, budget={"type": "limit", "max_list_cost": {"amount": new_cap, "currency": "USD"}})
        meta["budget_cents"] = new_cap
        runner.save_meta()
        print(f"Budget raised to ${int(new_cap) / 100:,.2f}; paused work resumes.")
    finish(client, runner, runner.follow(kickoff))


def finish(client, runner: Runner, verdict: str) -> None:
    if verdict == "detached":
        return
    print("\nDownloading /mnt/session/outputs/ ...")
    download_outputs(client, runner.sid)
    print(f"Run files: {runner.state_dir}")
    if verdict == "done" and any(QUEUE_DIR.glob(f"{runner.sid}_*.json")):
        print("Lessons are waiting for review: python client/apply_lessons.py")


def cmd_message(args) -> None:
    """Send one steering message to a running session without following it (another client may be following)."""
    client = make_client()
    client.beta.sessions.events.send(session_id=args.session, events=[
        {"type": "user.message", "content": [{"type": "text", "text": args.text}]}])
    print(f"Sent to {args.session}.")


def cmd_download(args) -> None:
    download_outputs(make_client(), args.session, Path(args.out) if args.out else None)


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    s = sub.add_parser("start", help="upload inputs, create the session and follow it")
    s.add_argument("--event", required=True, help="event slug, used in the title and the run-<event> store name")
    s.add_argument("--brief", required=True, help="Hackathon Brief (templates/hackathon_brief.md)")
    s.add_argument("--benchmarks", required=True, help="Winner Benchmarks (templates/winner_benchmarks.md)")
    s.add_argument("--unattended", action="store_true", help="outcome in initial_events; no prompts; deny escalations")
    s.add_argument("--budget-cents", help="session budget in whole US cents (default GM_BUDGET_CENTS or 15000)")
    s.add_argument("--max-iterations", help="outcome grader iterations, 1-20 (default GM_MAX_ITERATIONS or 3)")
    s.add_argument("--run-store-id", help="existing run-<event> memory store")
    s.add_argument("--create-run-store", action="store_true", help="create the run-<event> memory store")
    s.add_argument("--vault-ids", help="comma-separated vault IDs for spike credentials")
    s.add_argument("--mvp", action="store_true", help="use agents/orchestrator-mvp.md (Part 12.10 steps 1-3); no outcome")
    s.add_argument("--candidates", help="folder of candidate .json/.md files for the Stage 7 tournament")
    s.add_argument("--prior", help="folder of a previous session's exported /workspace files to restore (export_session.py)")
    s.add_argument("--note", help="operator's plan for this session, appended to the kickoff (scope, stages, frugality)")
    s.add_argument("--no-outcome", action="store_true",
                   help="unattended without the dossier outcome (for staged sessions that stop before Stage 9)")
    s.add_argument("--yes", action="store_true", help="do not ask before creating resources")
    s.set_defaults(func=cmd_start)
    r = sub.add_parser("resume", help="reattach to a session and rebuild state from its events")
    r.add_argument("--session", required=True)
    r.add_argument("--unattended", action="store_true", help="treat the session as unattended from now on")
    r.add_argument("--budget-cents", help="raise (or lower) the session budget, in whole US cents, before following")
    r.add_argument("--message", help="send this steering message to the lead after reconnecting")
    r.add_argument("--outcome", action="store_true",
                   help="send the Level-6 dossier rubric as user.define_outcome (uploads the rubric if needed)")
    r.add_argument("--max-iterations", type=int, help="outcome grader iterations for --outcome, 1-20")
    r.add_argument("--yes", action="store_true", help="do not ask before changing the budget")
    r.set_defaults(func=cmd_resume)
    m = sub.add_parser("message", help="send one steering message to a session (does not follow it)")
    m.add_argument("--session", required=True)
    m.add_argument("--text", required=True)
    m.set_defaults(func=cmd_message)
    d = sub.add_parser("download", help="download /mnt/session/outputs/ of a session")
    d.add_argument("--session", required=True)
    d.add_argument("--out", help="target folder (default client/runs/<session>/outputs)")
    d.set_defaults(func=cmd_download)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
