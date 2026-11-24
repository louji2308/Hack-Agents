---
name: schemas
description: "Use before writing or validating any JSON or JSONL state file: Event, BenchmarkRecord, Genome, Candidate, Claim (claims.jsonl), MatchRecord (matches.jsonl), SeatScorecard, DistanceReport, SpikeResult, gates.json, and the handoff.md headings. Machine-checkable JSON Schemas (2020-12) for each record are bundled in this skill folder as *.schema.json; validate with python jsonschema."
---

# APPENDIX A — SCHEMAS

All files are JSON (or JSONL, one object per line). IDs are stable slugs. Every object carries `created_by` (seat), `stage`, and `ts` (ISO-8601). Keep task-tracking state (gates, registry) in JSON rather than prose: agents rewrite prose freely but tend to respect structured fields.

### A.1 Event
```json
{
  "id": "evt_cal-hacks-13",
  "name": "", "edition": "", "url": "", "platform": "",
  "start": "", "end": "", "build_hours": 36, "format": "in-person|virtual",
  "theme": "", "tracks": [""],
  "prizes": [{"name": "", "sponsor": null, "requirement_verbatim": "", "value": ""}],
  "judging": {
    "criteria": [{"name": "", "weight": 0.25, "source": "stated|inferred"}],
    "mechanism": "panel|crowd|sponsor|rubric|research|mixed",
    "format": "live|video|expo|async", "demo_seconds": 180,
    "judges": [{"name": "", "role": "", "links": [""]}]
  },
  "rules": {
    "eligibility": "", "prior_work": "", "continuity_tracks": [""],
    "stack_mandates": [""], "ip_license": "", "submission": "", "ai_disclosure": ""
  },
  "team": {
    "size": 3, "skills": [""], "domain_access": [""], "prior_work_allowed": [""],
    "tier": "T1|T2|T3|T4", "tier_source": "stated|assumed", "budget": ""
  },
  "gaps": ["field: assumption taken"]
}
```

### A.2 BenchmarkRecord
```json
{
  "id": "bm_<event>_<project>",
  "event": "", "year": 2025, "track": "", "placement": "1st|finalist|sponsor|hm|none",
  "links": {"gallery": "", "repo": "", "video": "", "writeup": ""},
  "claim": "", "mechanism": "", "proof": "", "stakes": "", "demo_moment": "",
  "team_background": "", "why_it_won": {"text": "", "source_type": "judge|organizer|inference", "source": ""},
  "confidence": "high|medium|low",
  "current_level": "L1..L6", "rerating_note": ""
}
```

### A.3 Genome
```json
{
  "id": "gn_<id>",
  "source": "benchmark|candidate",
  "genes": {
    "G1_stakes":    {"value": "", "evidence": ["claim_id"], "transferability": 0.0, "decay": "fresh|aging|expired"},
    "G2_mechanism": {"value": "", "class": "algorithmic|systems|data|interaction|hardware|ml", "evidence": [], "transferability": 0.0, "decay": ""},
    "G3_receipt":   {"value": "", "type": "live|benchmark|users|deployment|independent_data|money", "evidence": [], "transferability": 0.0, "decay": ""},
    "G4_position":  {"value": "", "evidence": [], "transferability": 0.0, "decay": ""},
    "G5_window":    {"value": "", "date": "YYYY-MM", "evidence": [], "transferability": 0.0, "decay": ""},
    "G6_demo":      {"value": "", "memory_token": "", "evidence": [], "transferability": 0.0, "decay": ""},
    "G7_fit":       {"value": "", "rubric_lines": [""], "sponsor": null, "evidence": [], "transferability": 0.0, "decay": ""},
    "G8_scope":     {"value": "", "not_build": [""], "evidence": [], "transferability": 0.0, "decay": ""}
  },
  "epistasis": ["G2 only works with G4 because ..."]
}
```

### A.4 Candidate
```json
{
  "id": "cand_<gen>_<n>",
  "genome_id": "gn_...",
  "one_liner": "The only X that Y for Z",
  "arena": "arena_id",
  "origin": {"seat": "S3", "thread": "sthr_...", "diet": "", "seed": "analogy-first",
             "operator": "blind|mutate|crossover|bridge|transplant|invert|simplify|escalate|fresh",
             "parents": ["cand_..."]},
  "probe_flags": {"prior_violation": false, "bridge": false},
  "level": "L0..L6",
  "gates": {"L1": null, "L2": null, "L3": null, "L4": null, "L5": null, "L6": null},
  "elo": 1200, "niche": {"arena": "", "mechanism_class": "", "proof_type": ""},
  "status": "alive|killed|stepping_stone|finalist|winner",
  "kill_reason": null
}
```

### A.5 Claim (Claim Registry, `claims.jsonl`)
```json
{
  "id": "clm_000123",
  "text": "Median latency of approach X on 60 samples is 410 ms (p95 780 ms)",
  "type": "measurement|citation|inference|assumption",
  "source": {"kind": "url|file|log|spike", "ref": "", "quote_or_value": "", "accessed": "YYYY-MM-DD"},
  "confidence": 0.0,
  "used_in": ["cand_...", "dossier"],
  "audit": {"status": "unchecked|verified|failed|quarantined", "by": "S13", "note": ""}
}
```

### A.6 MatchRecord (`matches.jsonl`)
```json
{
  "id": "m_000045", "a": "cand_...", "b": "cand_...",
  "order": "ab|ba", "judge": "S8|lens:<name>|foreign",
  "winner": "a|b|tie", "margin": "slight|clear|decisive",
  "deciding_lines": ["rubric line ..."], "persona": "event-judge-2",
  "weight": 1.0, "elo_after": {"a": 0, "b": 0}
}
```

### A.7 SeatScorecard
```json
{
  "seat": "S6", "variant": "default|bench-1",
  "gauntlet": {"test_id": "", "score": 0.0, "pass": true},
  "brier": 0.0, "contribution": 0.0, "uniqueness": 0.0, "evidence_hygiene": 0.0,
  "status": "certified|provisional|uncertified|relegated", "history": []
}
```

### A.8 DistanceReport
```json
{
  "candidate": "cand_...",
  "neighbors": [
    {"name": "", "link": "", "kind": "winner|gallery|repo|paper|product",
     "gene_match": {"G1": "same|adjacent|different", "G2": "", "G3": "", "G4": "", "G5": "", "G6": "", "G7": "", "G8": ""},
     "clone_distance": 0}
  ],
  "verdict": "exists|adjacent|distinct",
  "delta_statement": "",
  "contamination_flag": false,
  "queries_run": [""]
}
```

### A.9 SpikeResult
```json
{
  "candidate": "cand_...", "assumption": "", "code_path": "spikes/<id>/run.py",
  "n": 60, "metric": "", "result": "", "interval": "", "baseline": "",
  "verdict": "pass|fail|inconclusive", "ran_at": "ISO-8601"
}
```

### A.10 Gates and handoff
```json
// gates.json — only the named graders may set true/false
{ "cand_...": { "L1": {"pass": true, "by": ["P1","S7"], "evidence": ["contracts/stage_0.md"]},
                "L2": {"pass": null, "by": [], "evidence": []} } }
```
```markdown
<!-- handoff.md -->
## Changed (files + evidence)
## Gates flipped (candidate, level, by, evidence)
## Open questions
## Risks
## Next best action
## Budget (spent / remaining / per stage)
```
