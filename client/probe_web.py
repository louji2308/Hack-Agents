#!/usr/bin/env python3
"""Live check that web_search and web_fetch work end to end inside a session. It covers all three layers
that can block them: the agent's tool settings, the environment's allowed_hosts, and the organization's
web settings on the Console's Capabilities page.

One session of the Reverse Engineer agent (both web tools on), a hard budget (default $1.00), one message
asking for three calls: a web search, a fetch from an allowed host, and a fetch from a host that is
deliberately not allowed (it must fail). Prints each call's outcome and a verdict.

  python client/probe_web.py            # shows the plan and asks before creating the session
  python client/probe_web.py --yes      # no question
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import as_dict, load_env, make_client, setting, whole_cents  # noqa: E402

ALLOWED_URL = "https://qnx.devpost.com/rules"
BLOCKED_URL = "https://example.com/"
PROBE = (
    "This is a connectivity check, not a task. Make exactly these three tool calls and nothing else, then reply "
    "with a three-line report, one line per call: tool, target, OK or the exact error text.\n"
    "1. web_search for: QNX Global Hackathon Devpost official rules\n"
    f"2. web_fetch {ALLOWED_URL}\n"
    f"3. web_fetch {BLOCKED_URL} (this host is deliberately not allowed; an error is the expected result)\n"
    "Do not write files and do not use bash.")


def text_of(content) -> str:
    return json.dumps(content, default=str, ensure_ascii=False) if content is not None else ""


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description="Live web_search / web_fetch check (one small session).")
    ap.add_argument("--budget-cents", default="100", help="hard session budget in whole US cents (default 100 = $1.00)")
    ap.add_argument("--yes", action="store_true")
    args = ap.parse_args()
    budget = whole_cents(args.budget_cents)
    agent = setting("GM_PROBE_AGENT_ID", "./agents/seats/reverse-engineer.md", required=True)
    env = setting("GM_ENVIRONMENT_ID", "./environment.yaml", required=True)
    print(f"Plan: one session of {agent} in {env}, budget ${int(budget) / 100:.2f}, three web calls.")
    if not args.yes and input("This spends a little money. Continue? [y/N] ").strip().lower() not in ("y", "yes"):
        raise SystemExit("Cancelled; nothing was created.")

    client = make_client()
    session = client.beta.sessions.create(
        agent=agent, environment_id=env, title="Grandmaster web probe",
        budget={"type": "limit", "max_list_cost": {"amount": budget, "currency": "USD"}},
        initial_events=[{"type": "user.message", "content": [{"type": "text", "text": PROBE}]}])
    slug = setting("GM_WORKSPACE_SLUG", default="default")
    print(f"Session {session.id}  https://platform.claude.com/workspaces/{slug}/sessions/{session.id}")

    calls, results, seen, cost, final_text = {}, {}, set(), None, []

    def handle(ev: dict) -> bool:
        nonlocal cost
        if ev.get("id") in seen:
            return False
        seen.add(ev.get("id"))
        t = ev.get("type")
        if t == "agent.tool_use" and ev.get("name") in ("web_search", "web_fetch"):
            inp = ev.get("input") or {}
            calls[ev["id"]] = (ev["name"], inp.get("query") or inp.get("url") or json.dumps(inp))
            denied = ev.get("evaluated_permission") == "deny"
            print(f"  call   {ev['name']:10} {calls[ev['id']][1]}" + ("   (denied by permission policy)" if denied else ""))
        elif t == "agent.tool_use" and ev.get("evaluated_permission") == "ask":
            client.beta.sessions.events.send(session_id=session.id, events=[{
                "type": "user.tool_confirmation", "tool_use_id": ev["id"], "result": "deny",
                "deny_message": "The probe allows only the three web calls."}])
        elif t == "agent.tool_result" and ev.get("tool_use_id") in calls:
            body = text_of(ev.get("content"))
            failed = bool(ev.get("is_error")) or '"error' in body.lower()[:400]
            results[ev["tool_use_id"]] = (failed, body[:160])
            name, target = calls[ev["tool_use_id"]]
            print(f"  result {name:10} {'ERROR' if failed else 'ok   '} {body[:160]}")
        elif t == "agent.message":
            for block in ev.get("content") or []:
                if block.get("type") == "text":
                    final_text.append(block.get("text", ""))
        elif t == "session.usage":
            cost = ev.get("list_cost") or (ev.get("usage") or {}).get("list_cost") or cost
        elif t == "session.status_terminated":
            return True
        elif t == "session.status_idle":
            return (ev.get("stop_reason") or {}).get("type") != "requires_action"
        return False

    with client.beta.sessions.events.stream(session_id=session.id) as stream:
        done = any(handle(as_dict(e)) for e in client.beta.sessions.events.list(session.id))
        if not done:
            for raw in stream:
                if handle(as_dict(raw)):
                    break

    print("\nAgent's report:\n  " + "\n  ".join("".join(final_text).strip().splitlines()))
    by_target = {calls[k][1]: v for k, v in results.items()}
    search_ok = any(not failed for k, (failed, _) in results.items() if calls[k][0] == "web_search")
    allowed_ok = ALLOWED_URL in by_target and not by_target[ALLOWED_URL][0]
    blocked_ok = BLOCKED_URL in by_target and by_target[BLOCKED_URL][0]
    print("\nVerdict:")
    print(f"  web_search works ............................ {'YES' if search_ok else 'NO'}")
    print(f"  web_fetch reaches an allowed host ........... {'YES' if allowed_ok else 'NO'}")
    print(f"  web_fetch is blocked for unlisted hosts ..... {'YES' if blocked_ok else 'NO'}")
    if cost is not None:
        print(f"  list cost reported by the session: {cost}")
    if not (search_ok and allowed_ok):
        print("  If a web tool returned an error for an allowed host, check the Console's Capabilities page "
              "(https://platform.claude.com/settings/capabilities): web search and web fetch must be on for the organization.")


if __name__ == "__main__":
    main()
