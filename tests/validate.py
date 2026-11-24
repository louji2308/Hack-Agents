#!/usr/bin/env python3
"""Static verification of the generated Grandmaster repository (Phase 3). No API calls, no network.

    python tests/validate.py            # all checks; exit code 1 on any FAIL
    python tests/validate.py --verbose  # also list every passing item

Needs pyyaml and jsonschema. Checks:
  1. frontmatter parses, has required fields, and validates against the vendored `ant apply` schemas
  2. multiagent rules: no seat has a multiagent block; every predefined_agents list has 1-20 unique,
     existing agents
  3. every seat in the Part 12.4 table has a file, appears in a lead list, and matches its table row
     (model, web tools, bash, skills) except for the exceptions recorded in BUILD_REPORT.md
  4. every skill an agent references exists
  5. every tagged block of the build file appears verbatim (whitespace-normalized) in a generated file;
     intentional [CONFIG] adaptations are applied as explicit substitutions first, and printed
  6. the 12 Laws of the Part 12.3 lead prompt appear verbatim in the lead prompts
  7. custom tool names: not mcp__/ant__, not a built-in tool name, valid pattern
  8. budget amounts are whole-cent strings
  plus: bash uses the auto policy (D2), seat preamble and FILES/Return lines, JSON Schemas valid and
  bundled copies identical (D18), single inference geography, secrets scan, hidden checks never
  uploaded, client compiles, client offline tests pass.
"""
from __future__ import annotations

import json
import py_compile
import re
import subprocess
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "level6-hackathon-grandmaster-build-file.md"
PLATFORM = Path(__file__).resolve().parent / "platform_schemas"
VERBOSE = "--verbose" in sys.argv

MODELS = {"Opus": "claude-opus-5-5", "Sonnet": "claude-sonnet-5-5", "Haiku": "claude-haiku-5-5"}
ALLOWED_MODELS = set(MODELS.values()) | {"claude-fable-5-2"}
BUILTIN_TOOLS = {"bash", "read", "write", "edit", "glob", "grep", "web_fetch", "web_search"}
LEADS = ["agents/orchestrator.md", "agents/orchestrator-mvp.md"]
MVP_SEATS = {"evidence-auditor", "reverse-engineer", "prior-art-hunter", "judge-simulator", "meta-reviewer", "cold-reader"}
MVP_LINE = ("MVP MODE: only Stages 0, 1 and 4 and the Stage 7 tournament on candidates supplied in "
            "/workspace/candidates/ are active; skip other stages and report what you skipped.")

# Deviations from the Part 12.4 table that BUILD_REPORT.md records (file -> field -> expected value)
TABLE_EXCEPTIONS = {
    "evidence-auditor": {"web_search": False},                    # B2
    "principal-engineer": {"extra_skills": {"schemas"}},          # B3
    "demo-engineer": {"extra_skills": {"schemas"}},               # B3
}

results: list[tuple[str, str, str]] = []


def record(status: str, check: str, detail: str = "") -> None:
    results.append((status, check, detail))


def ok(check, detail=""):
    record("PASS", check, detail)


def fail(check, detail):
    record("FAIL", check, detail)


def note(check, detail):
    record("NOTE", check, detail)


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def frontmatter(path: Path) -> tuple[dict, str]:
    lines = path.read_text(encoding="utf-8").split("\n")
    if not lines or lines[0] != "---":
        raise ValueError("no frontmatter")
    end = lines.index("---", 1)
    data = yaml.safe_load("\n".join(lines[1:end])) or {}
    return data, "\n".join(lines[end + 1:])


# ============================================================================ build-file parsing

SPEC_LINES = SPEC.read_text(encoding="utf-8").split("\n")
HEADS = []  # (index, level, title) outside code fences
_fence = False
for _i, _l in enumerate(SPEC_LINES):
    if _l.strip().startswith("```"):
        _fence = not _fence
        continue
    if not _fence:
        _m = re.match(r"^(#{1,6})\s+(.*)$", _l)
        if _m:
            HEADS.append((_i, len(_m.group(1)), _m.group(2)))
TAG = re.compile(r"`\[(SYSTEM:[^\]]+|SKILL:[^\]]+|RUBRIC:[^\]]+|CONFIG)\]`")


def find_head(pattern: str):
    hits = [h for h in HEADS if re.search(pattern, h[2])]
    if len(hits) != 1:
        raise LookupError(f"heading {pattern!r} matched {len(hits)} times")
    return hits[0]


def clean_heading(title: str) -> str:
    t = re.sub(r"\s*\([^()]*condensed[^()]*\)", "", title)
    t = re.sub(r"\s*`\[(?:SYSTEM|SKILL|RUBRIC|CONFIG|MEMORY-SEED)(?::[^\]]+)?\]`", "", t)
    t = re.sub(r"\s*\+\s*$", "", t)
    return t.strip()


def region(index: int, level: int, any_heading: bool) -> list[str]:
    end = len(SPEC_LINES)
    for j, lv, _ in HEADS:
        if j > index and (any_heading or lv <= level):
            end = j
            break
    body = SPEC_LINES[index + 1:end]
    while body and body[-1].strip() in ("", "---"):
        body.pop()
    return body


def clean_prose(lines: list[str]) -> list[str]:
    out, fence = [], False
    for line in lines:
        if line.strip().startswith("```"):
            fence = not fence
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        out.append(f"{m.group(1)} {clean_heading(m.group(2))}" if m and not fence else line)
    return out


def code_blocks(lines: list[str]) -> list[str]:
    blocks, cur = [], None
    for line in lines:
        if line.strip().startswith("```"):
            if cur is None:
                cur = []
            else:
                blocks.append("\n".join(cur))
                cur = None
        elif cur is not None:
            cur.append(line)
    return blocks


def section_text(pattern: str) -> str:
    i, lv, title = find_head(pattern)
    return "#" * lv + " " + clean_heading(title) + "\n\n" + "\n".join(clean_prose(region(i, lv, False)))


def tagged_blocks() -> list[dict]:
    """Every tagged block: prose for [SKILL:*] and [SYSTEM:<seat>]; code blocks for [CONFIG],
    [RUBRIC:*] and [SYSTEM:lead]."""
    out = []
    for i, lv, title in HEADS:
        tags = TAG.findall(title)
        if not tags:
            continue
        prose = any(t.startswith("SKILL:") or (t.startswith("SYSTEM:") and t != "SYSTEM:lead") for t in tags)
        label = f"{clean_heading(title)} [{', '.join(tags)}]"
        if prose:
            text = "\n".join(clean_prose(region(i, lv, False)))
            out.append({"label": label, "kind": "prose", "text": text, "title": title})
        else:
            for n, block in enumerate(code_blocks(region(i, lv, True)), 1):
                out.append({"label": f"{label} block {n}", "kind": "code", "text": block, "title": title})
    return out


# ============================================================================ loading generated files

AGENT_FILES = sorted((ROOT / "agents").rglob("*.md"))
SEAT_FILES = sorted((ROOT / "agents" / "seats").glob("*.md"))
AGENTS: dict[str, tuple[dict, str]] = {}
for p in AGENT_FILES:
    try:
        AGENTS[p.relative_to(ROOT).as_posix()] = frontmatter(p)
    except Exception as e:  # reported in check 1
        AGENTS[p.relative_to(ROOT).as_posix()] = ({"__error__": str(e)}, "")


def tool_state(cfg: dict) -> dict:
    """Effective enabled flag and permission policy per built-in tool."""
    state = {name: {"enabled": False, "policy": None} for name in BUILTIN_TOOLS}
    for tool in cfg.get("tools") or []:
        if isinstance(tool, dict) and tool.get("type") == "agent_toolset_20260401":
            default = tool.get("default_config") or {}
            base = default.get("enabled", True)
            base_policy = (default.get("permission_policy") or {}).get("type")
            for name in BUILTIN_TOOLS:
                state[name] = {"enabled": base if base is not None else True, "policy": base_policy}
            for c in tool.get("configs") or []:
                s = state[c["name"]]
                if c.get("enabled") is not None:
                    s["enabled"] = c["enabled"]
                if c.get("permission_policy"):
                    s["policy"] = c["permission_policy"].get("type")
    return state


def model_id(cfg: dict) -> str | None:
    m = cfg.get("model")
    return m.get("id") if isinstance(m, dict) else m


def skill_names(cfg: dict) -> set[str]:
    return {Path(str(s)).name for s in cfg.get("skills") or [] if isinstance(s, str)}


# ============================================================================ checks

def check_frontmatter() -> None:
    agent_schema = Draft202012Validator(json.loads((PLATFORM / "agent.json").read_text(encoding="utf-8")))
    for rel, (cfg, body) in AGENTS.items():
        if "__error__" in cfg:
            fail("1 frontmatter parses", f"{rel}: {cfg['__error__']}")
            continue
        missing = [k for k in ("name", "description", "model") if not cfg.get(k)]
        errors = [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message[:120]}" for e in agent_schema.iter_errors(cfg)]
        if model_id(cfg) not in ALLOWED_MODELS:
            errors.append(f"model {model_id(cfg)!r} not in {sorted(ALLOWED_MODELS)}")
        if not body.strip():
            errors.append("empty system prompt")
        if missing or errors:
            fail("1 agent frontmatter", f"{rel}: missing {missing} {errors}")
        else:
            ok("1 agent frontmatter", rel)
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        try:
            cfg, body = frontmatter(p)
        except Exception as e:
            fail("1 skill frontmatter", f"{p}: {e}")
            continue
        name, desc = str(cfg.get("name", "")), str(cfg.get("description", ""))
        problems = []
        if name != p.parent.name or not re.fullmatch(r"[a-z0-9-]{1,64}", name):
            problems.append(f"name {name!r} must equal the folder and use a-z, 0-9, '-' (<= 64)")
        if not desc or len(desc) > 1024 or re.search(r"[<>]", desc + name):
            problems.append("description must be 1-1024 characters without XML tags")
        if not desc.lower().startswith("use "):
            problems.append("description should say when to use the skill")
        if not body.strip():
            problems.append("empty body")
        (fail if problems else ok)("1 skill frontmatter", f"{p.parent.name}: {problems}" if problems else p.parent.name)
    ms_schema = Draft202012Validator(json.loads((PLATFORM / "memory_store.json").read_text(encoding="utf-8")))
    for p in sorted((ROOT / "memory").glob("*.yaml")):
        cfg = yaml.safe_load(p.read_text(encoding="utf-8"))
        errors = [e.message[:120] for e in ms_schema.iter_errors(cfg)]
        if not cfg.get("name"):
            errors.append("missing name")
        if cfg.get("type") != "memory_store":
            errors.append("needs `type: memory_store` (outside memory_stores/, BUILD_REPORT X2)")
        (fail if errors else ok)("1 memory store", f"{p.name}: {errors}" if errors else p.name)
    env_schema = Draft202012Validator(json.loads((PLATFORM / "environment.json").read_text(encoding="utf-8")))
    env = yaml.safe_load(read("environment.yaml"))
    errors = [e.message[:120] for e in env_schema.iter_errors(env)]
    net = (env.get("config") or {}).get("networking") or {}
    if not env.get("name"):
        errors.append("missing name")
    if net.get("type") != "limited" or not net.get("allowed_hosts"):
        errors.append("networking must be limited with a non-empty allowed_hosts list")
    if (env.get("config") or {}).get("packages") and not net.get("allow_package_managers"):
        errors.append("packages require allow_package_managers: true")
    if "PER EVENT — START" not in read("environment.yaml"):
        errors.append("missing the marked PER EVENT section")
    (fail if errors else ok)("1 environment", f"{errors}" if errors else f"{len(net.get('allowed_hosts', []))} curated hosts")


def check_multiagent() -> None:
    for rel, (cfg, _) in AGENTS.items():
        if rel.startswith("agents/seats/") or rel.startswith("agents/bench/"):
            (fail if "multiagent" in cfg else ok)("2 seat has no multiagent block", rel)
    for rel in LEADS:
        cfg = AGENTS[rel][0]
        ma = cfg.get("multiagent") or {}
        for key in ("subagents", "workflows"):
            setting = ma.get(key) or {}
            refs = setting.get("predefined_agents") or []
            problems = []
            if not 1 <= len(set(refs)) <= 20:
                problems.append(f"{len(set(refs))} unique agents (must be 1-20)")
            if len(set(refs)) != len(refs):
                problems.append("duplicate entries")
            for ref in refs:
                target = (ROOT / rel).parent / ref
                if not target.is_file():
                    problems.append(f"missing {ref}")
                elif "multiagent" in AGENTS.get(target.resolve().relative_to(ROOT).as_posix(), ({}, ""))[0]:
                    problems.append(f"{ref} has a multiagent block")
            if (setting.get("inline_agents") or {}).get("type") != "disabled":
                problems.append("inline_agents should be disabled (only certified seats work)")
            (fail if problems else ok)("2 predefined_agents list", f"{rel} {key}: {problems or f'{len(refs)} agents'}")
    mvp = AGENTS["agents/orchestrator-mvp.md"][0].get("multiagent") or {}
    listed = {Path(r).stem for k in ("subagents", "workflows") for r in (mvp.get(k) or {}).get("predefined_agents") or []}
    (ok if listed == MVP_SEATS else fail)("2 MVP lead lists only the six MVP seats",
                                          f"listed {sorted(listed)}" if listed != MVP_SEATS else "")


def seat_table() -> list[dict]:
    i, _, _ = find_head(r"^Seat configuration table")
    rows = []
    for line in SPEC_LINES[i + 1:]:
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells[0] in ("File", "") or set(cells[0]) <= {"-"}:
            continue
        rows.append({"file": re.sub(r"\s*\(.*\)", "", cells[0]).strip(), "model": cells[1], "web": cells[2],
                     "bash": cells[3], "skills": cells[4], "notes": cells[5] if len(cells) > 5 else ""})
    return rows


def check_seat_table() -> None:
    rows = seat_table()
    full = AGENTS["agents/orchestrator.md"][0].get("multiagent") or {}
    listed = {Path(r).stem for k in ("subagents", "workflows") for r in (full.get(k) or {}).get("predefined_agents") or []}
    (ok if len(rows) == 16 else fail)("3 seat table parsed", f"{len(rows)} rows")
    for row in rows:
        rel = f"agents/seats/{row['file']}.md"
        if rel not in AGENTS:
            fail("3 seat file exists", rel)
            continue
        cfg = AGENTS[rel][0]
        problems = []
        if row["file"] not in listed:
            problems.append("not in any list of agents/orchestrator.md")
        exc = TABLE_EXCEPTIONS.get(row["file"], {})
        wanted_models = {MODELS[m] for m in MODELS if re.search(rf"\b{m}\b", row["model"].split("(")[0])}
        if model_id(cfg) not in wanted_models:
            problems.append(f"model {model_id(cfg)} vs table {row['model']!r}")
        if "high effort" in row["model"] and (cfg.get("model") or {}).get("effort") != "high":
            problems.append("table says high effort")
        state = tool_state(cfg)
        web_on = row["web"].replace("*", "").strip().lower().startswith("on")
        for tool in ("web_search", "web_fetch"):
            want = exc.get(tool, web_on)
            if state[tool]["enabled"] != want:
                problems.append(f"{tool} {'on' if state[tool]['enabled'] else 'off'}, expected {'on' if want else 'off'}")
        bash_on = row["bash"].replace("*", "").strip().lower().startswith("on")
        if state["bash"]["enabled"] != bash_on:
            problems.append(f"bash {'on' if state['bash']['enabled'] else 'off'} vs table")
        table_skills = set() if row["skills"].strip() in ("—", "-", "") else {s.strip() for s in row["skills"].split(",")}
        want_skills = table_skills | exc.get("extra_skills", set())
        if skill_names(cfg) != want_skills:
            problems.append(f"skills {sorted(skill_names(cfg))} vs {sorted(want_skills)}")
        if row["file"] == "meta-reviewer":
            names = {t.get("name") for t in cfg.get("tools") or [] if isinstance(t, dict) and t.get("type") == "custom"}
            if names != {"cert_score", "propose_lesson", "audit_log"}:
                problems.append(f"custom tools {sorted(names)}")
        (fail if problems else ok)("3 seat matches table", f"{row['file']}: {problems}" if problems else row["file"])
    if TABLE_EXCEPTIONS:
        note("3 table exceptions (BUILD_REPORT B2, B3)", "; ".join(f"{k}: {v}" for k, v in TABLE_EXCEPTIONS.items()))


def check_skill_refs() -> None:
    for rel, (cfg, _) in AGENTS.items():
        for s in cfg.get("skills") or []:
            target = (ROOT / rel).parent / str(s)
            (ok if (target / "SKILL.md").is_file() else fail)("4 skill reference resolves", f"{rel} -> {s}")


# Explicit substitutions for [CONFIG] blocks whose generated form deviates on purpose.
LEAD_SKILLS_OLD = ("skills:\n  - type: custom\n    skill_id: <funnel-protocol skill id>\n  - type: custom\n"
                   "    skill_id: <long-running-ops skill id>\n  - type: custom\n    skill_id: <schemas skill id>\n"
                   "  - type: custom\n    skill_id: <dossier-template skill id>")
ADAPTATIONS = {
    r"^12\.3 Lead agent": [
        ("X1 skills as paths", LEAD_SKILLS_OLD,
         "skills: # paths: ant apply pins each to {type: custom, skill_id, version} (BUILD_REPORT X1)\n"
         "  - ../skills/funnel-protocol\n  - ../skills/long-running-ops\n  - ../skills/schemas\n  - ../skills/dossier-template"),
        ("B9 effort high", "model:\n  id: claude-opus-5-5\n",
         "model:\n  id: claude-opus-5-5\n  effort: high # Opus 5.5 defaults to medium (BUILD_REPORT B9)\n"),
        ("D16 web off + B1 bash auto", "tools:\n  - type: agent_toolset_20260401\n",
         "tools:\n  - type: agent_toolset_20260401\n    configs:\n"
         "      - { name: web_search, enabled: false } # the lead routes; seats research (BUILD_REPORT D16)\n"
         "      - { name: web_fetch,  enabled: false }\n"
         "      - { name: bash, permission_policy: { type: auto } } # BUILD_REPORT D2\n"),
        ("12.3 frontmatter only", "\n---\n<LEAD SYSTEM PROMPT — paste the block below>", ""),
    ],
    r"^Environment — networking": [
        ("D15 allow_mcp_servers false", "allow_mcp_servers: true           # only if an agent declares an MCP server",
         "allow_mcp_servers: false          # only if an agent declares an MCP server (none does: BUILD_REPORT D15)"),
    ],
}
TEMPLATED = r"^Template"          # instantiated once per seat: fixed lines must appear in each seat file
CLIENT_SKETCH = r"^12\.9 Starting a run"
CLIENT_ELEMENTS = [  # 12.9 [CONFIG] sketch elements that client/run.py must implement
    "client.files.upload(file=", "client.beta.sessions.create(", "environment_id=environment",
    'title=f"Grandmaster run - {args.event}"', '"max_list_cost": {"amount": budget, "currency": "USD"}',
    '"mount_path": "/hackathon_brief.md"', '"mount_path": "/winner_benchmarks.md"',
    '"instructions": "Cross-event corpus. Reference only."', '"instructions": "Lessons from past runs. Read at Stage 0."',
    '"instructions": "This event\'s state snapshots for resumption."', '"access": "read_only"', '"access": "read_write"',
    'kwargs["vault_ids"]', 'kwargs["initial_events"]', '"type": "user.define_outcome"',
    'client.beta.sessions.events.stream(', '"agent.custom_tool_use"', '"cert_score"', '"propose_lesson"', '"audit_log"',
    '"type": "user.custom_tool_result"', '"custom_tool_use_id"', '"type": "user.tool_confirmation"', '"tool_use_id"',
    '"workflow_run.created"', '"workflow_run.status_ended"', '"end_turn"', 'client.beta.sessions.events.list(',
    'client.beta.files.list(scope_id=', "ATTENDED_KICKOFF",
]


def check_tagged_blocks() -> None:
    generated = {}
    for pattern in ("agents/**/*.md", "skills/*/SKILL.md", "rubrics/level6-dossier.md", "environment.yaml",
                    "memory/*.yaml", "templates/*.md", "client/*.py"):
        for p in ROOT.glob(pattern):
            generated[p.relative_to(ROOT).as_posix()] = norm(p.read_text(encoding="utf-8"))
    run_py = read("client/run.py")
    missing = []
    for block in tagged_blocks():
        title, text = block["title"], block["text"]
        if re.search(TEMPLATED, title):
            # X1: the skills placeholder lines become paths (cold-reader has no skills)
            fixed = [norm(l) for l in text.split("\n") if l.strip() and "<" not in l and "---" != l.strip()
                     and l.strip() not in ("skills:", "- type: custom")]
            bad = []
            for p in SEAT_FILES:
                if p.stem == "prior-art-hunter":
                    continue  # built from the worked example instead
                body = norm(p.read_text(encoding="utf-8"))
                want = [f for f in fixed if not (p.stem == "meta-reviewer" and f.startswith("default_config"))]
                bad += [f"{p.stem}: {f}" for f in want if f not in body]
            (fail if bad else ok)("5 tagged block (template instantiated in 15 seats)", f"{block['label']}: {bad[:3]}" if bad else block["label"])
            if bad:
                missing.append(block["label"])
            continue
        if re.search(CLIENT_SKETCH, title):
            absent = [e for e in CLIENT_ELEMENTS if e not in run_py]
            (fail if absent else ok)("5 tagged block (client sketch implemented)", f"{block['label']}: missing {absent}" if absent
                                     else f"{block['label']}: {len(CLIENT_ELEMENTS)} elements present in client/run.py")
            if absent:
                missing.append(block["label"])
            continue
        applied = []
        for pattern, subs in ADAPTATIONS.items():
            if re.search(pattern, title):
                for name, old, new in subs:
                    if old not in text:
                        fail("5 adaptation applies", f"{block['label']}: '{name}' source text not found")
                    text = text.replace(old, new)
                    applied.append(name)
        needle = norm(text)
        if block["kind"] == "prose":
            needle = norm(clean_heading(needle))
        hits = [rel for rel, body in generated.items() if needle in body]
        if hits:
            ok("5 tagged block verbatim", f"{block['label']} -> {hits[0]}" + (f" (adapted: {', '.join(applied)})" if applied else ""))
            if applied:
                note("5 adapted [CONFIG] block", f"{block['label']}: {', '.join(applied)}")
        else:
            fail("5 tagged block verbatim", f"missing: {block['label']}")
            missing.append(block["label"])
    # The untagged 12.4 worked example that prior-art-hunter is built from (X1 paths, card pasted in)
    i, lv, _ = find_head(r"^Worked example")
    example = code_blocks(region(i, lv, True))[0]
    example = example.replace("skills:\n  - type: custom\n    skill_id: <reverse-engineering skill id>\n"
                              "  - type: custom\n    skill_id: <schemas skill id>",
                              "skills:\n  - ../../skills/reverse-engineering\n  - ../../skills/schemas # paths (BUILD_REPORT X1)")
    example = example.replace("[S6 card from Part 6.3]", section_text(r"`\[SYSTEM:prior-art-hunter\]`"))
    (ok if norm(example) in norm(read("agents/seats/prior-art-hunter.md")) else fail)(
        "5 12.4 worked example = prior-art-hunter.md (adapted: X1)", "agents/seats/prior-art-hunter.md")
    # The untagged 12.8 blocks the meta-reviewer must carry (custom tools)
    i, lv, _ = find_head(r"^Custom tools \(mechanical isolation")
    blocks = code_blocks(region(i, lv, True))
    meta = norm(read("agents/seats/meta-reviewer.md"))
    first = "\n".join(l for l in blocks[0].split("\n") if not l.startswith("# add to agents/seats/meta-reviewer.md"))
    first = first.replace("      - { name: web_fetch,  enabled: false }",
                          "      - { name: web_fetch,  enabled: false }\n"
                          "      - { name: bash,       enabled: true, permission_policy: { type: auto } } # BUILD_REPORT D2")
    for n, b in enumerate([first, blocks[1]], 1):
        (ok if norm(b) in meta else fail)("5 12.8 custom-tool block in meta-reviewer", f"block {n}")
    if missing:
        print("\nTagged blocks missing from generated files:\n  " + "\n  ".join(missing))


def lead_block() -> str:
    i, lv, _ = find_head(r"^Lead system prompt")
    return code_blocks(region(i, lv, True))[0]


def check_laws_and_lead_body() -> None:
    block = lead_block()
    laws = block[block.index("THE 12 LAWS"):block.index("FUNNEL (details")]
    for rel in LEADS:
        _, body = AGENTS[rel]
        (ok if norm(laws) in norm(body) else fail)("6 12 Laws verbatim in lead prompt", rel)
    full_body = AGENTS["agents/orchestrator.md"][1]
    (ok if full_body.strip() == block.strip() else fail)("6 lead body is exactly the Part 12.3 block (D1)", "agents/orchestrator.md")
    mvp_body = AGENTS["agents/orchestrator-mvp.md"][1]
    (ok if mvp_body.strip() == (MVP_LINE + "\n\n" + block).strip() else fail)(
        "6 MVP body = one MVP line + the Part 12.3 block", "agents/orchestrator-mvp.md")


def check_custom_tools() -> None:
    run_py = read("client/run.py")
    for rel, (cfg, _) in AGENTS.items():
        names = [t.get("name") for t in cfg.get("tools") or [] if isinstance(t, dict) and t.get("type") == "custom"]
        for name in names:
            problems = []
            if name.startswith(("mcp__", "ant__")):
                problems.append("reserved prefix")
            if name in BUILTIN_TOOLS:
                problems.append("matches a built-in tool")
            if not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", name):
                problems.append("invalid characters")
            if f'"{name}"' not in run_py:
                problems.append("client/run.py has no handler")
            (fail if problems else ok)("7 custom tool name", f"{rel}: {name} {problems if problems else ''}".strip())
        if len(names) != len(set(names)):
            fail("7 custom tool names unique", rel)


def check_budgets() -> None:
    found = []
    for rel in ("config.example.env", "client/run.py", "client/score.py", "client/apply_lessons.py", "client/seed_corpus.py"):
        text = read(rel)
        found += [(rel, v) for v in re.findall(r"GM_BUDGET_CENTS\s*=\s*(\S+)", text)]
        found += [(rel, v) for v in re.findall(r'GM_BUDGET_CENTS",\s*default="([^"]*)"', text)]
        found += [(rel, v) for v in re.findall(r'"amount":\s*"([^"]*)"', text)]
    found += [("build file 12.9", v) for v in re.findall(r'"amount":\s*"([^"]*)"', SPEC.read_text(encoding="utf-8"))]
    if not found:
        fail("8 budget amounts", "no budget amount found")
    for rel, value in found:
        (ok if re.fullmatch(r"[1-9][0-9]*", value) else fail)("8 budget is whole cents as a string", f"{rel}: {value!r}")
    (ok if "def whole_cents" in read("client/run.py") else fail)("8 client validates budgets at runtime", "whole_cents()")


def check_extras() -> None:
    # D2: bash on auto wherever it is enabled
    for rel, (cfg, _) in AGENTS.items():
        st = tool_state(cfg)["bash"]
        if st["enabled"]:
            (ok if st["policy"] == "auto" else fail)("D2 bash uses the auto policy", f"{rel}: {st['policy']}")
    # seat preamble and FILES / Return lines
    preamble = norm("You are one seat in a certified swarm. Write every factual claim to the Claim Registry with a source "
                    "or it does not exist. Work independently in Round 1; attack claims, not people, in Round 2; record "
                    "your dissent in writing.")
    for p in SEAT_FILES:
        body = norm(AGENTS[p.relative_to(ROOT).as_posix()][1])
        problems = [label for label, needle in (("preamble", preamble), ("FILES YOU MAY READ", "FILES YOU MAY READ"),
                                                ("FILES YOU WRITE", "FILES YOU WRITE:"), ("Return line", "Return to the lead:"))
                    if needle not in body]
        if "<" in body and re.search(r"<(diet paths|outputs|paste the seat card)", body):
            problems.append("unfilled template placeholder")
        (fail if problems else ok)("seat preamble and FILES/Return lines", f"{p.stem}: {problems}" if problems else p.stem)
    # JSON Schemas valid; bundled copies identical (D18)
    for p in sorted((ROOT / "schemas").glob("*.schema.json")):
        try:
            Draft202012Validator.check_schema(json.loads(p.read_text(encoding="utf-8")))
            twin = ROOT / "skills" / "schemas" / p.name
            same = twin.is_file() and twin.read_bytes() == p.read_bytes()
            (ok if same else fail)("JSON Schema valid and bundled in skills/schemas (D18)", p.name)
        except Exception as e:
            fail("JSON Schema valid", f"{p.name}: {e}")
    # single inference geography (all agents pin the same, or none)
    geos = {json.dumps((cfg.get("model") or {}).get("inference_geo") if isinstance(cfg.get("model"), dict) else None)
            for cfg, _ in AGENTS.values()}
    (ok if len(geos) == 1 else fail)("one inference geography across agents", str(geos))
    # secrets scan over everything git would track
    secret = re.compile(r"sk-ant-[A-Za-z0-9_-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|ANTHROPIC_API_KEY\s*=\s*\S{8,}")
    leaks = []
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and "keys" not in p.parts and p.name != ".env" \
                and p.suffix in (".md", ".py", ".yaml", ".yml", ".json", ".env", ".txt", ""):
            try:
                if secret.search(p.read_text(encoding="utf-8")):
                    leaks.append(p.relative_to(ROOT).as_posix())
            except UnicodeDecodeError:
                pass
    (fail if leaks else ok)("no secrets in the repository", ", ".join(leaks))
    ignore = read(".gitignore").split()
    need = [".env", "client/keys/", "client/lesson_queue/"]
    (ok if all(n in ignore for n in need) else fail)(".gitignore excludes secrets", ", ".join(n for n in need if n not in ignore))
    # hidden checks never reach a session
    refs = [rel for rel, (cfg, body) in AGENTS.items() if "hidden-checks" in body or "hidden-checks" in json.dumps(cfg)]
    refs += [p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md") if "hidden-checks" in p.read_text(encoding="utf-8")]
    guarded = 'ROOT / "rubrics" / "hidden-checks.md"' in read("client/run.py")
    (ok if not refs and guarded else fail)("hidden checks never uploaded or referenced", f"refs={refs} guard={guarded}")
    # client compiles and offline tests pass
    for rel in ("client/run.py", "client/score.py", "client/apply_lessons.py", "client/seed_corpus.py", "client/probe_web.py", "client/export_session.py"):
        try:
            py_compile.compile(str(ROOT / rel), doraise=True)
            ok("client compiles", rel)
        except py_compile.PyCompileError as e:
            fail("client compiles", f"{rel}: {e.msg}")
    proc = subprocess.run([sys.executable, str(ROOT / "tests" / "test_client.py")], capture_output=True, text=True)
    summary = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr.strip()[-300:]
    (ok if proc.returncode == 0 else fail)("client offline tests (tests/test_client.py)", summary)
    if proc.returncode != 0:
        print(proc.stdout[-3000:], proc.stderr[-2000:])


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    for check in (check_frontmatter, check_multiagent, check_seat_table, check_skill_refs, check_tagged_blocks,
                  check_laws_and_lead_body, check_custom_tools, check_budgets, check_extras):
        try:
            check()
        except Exception as e:  # a crashing check is a failure, not a pass
            fail(check.__name__, f"crashed: {type(e).__name__}: {e}")
    counts = {s: sum(1 for r in results if r[0] == s) for s in ("PASS", "FAIL", "NOTE")}
    for status, check, detail in results:
        if status != "PASS" or VERBOSE:
            print(f"{status:4}  {check}" + (f" — {detail}" if detail else ""))
    by_check = {}
    for status, check, _ in results:
        by_check.setdefault(check, []).append(status)
    print(f"\n{counts['PASS']} passed, {counts['FAIL']} failed, {counts['NOTE']} notes "
          f"across {len(by_check)} checks")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
