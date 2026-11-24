#!/usr/bin/env python3
"""Certification scoring (build file Part 8): recall, false-positive rate, Brier score,
Spearman rho, top-3 hit rate, and pairwise accuracy. Pure Python, no dependencies.

`score_cert()` is the backend of the `cert_score` custom tool (Part 12.8). It reads an answer
key from client/keys/ and returns METRICS ONLY: never key contents, never per-item verdicts.

Key files (client/keys/<test_id>.json, or keys_<test_id>.json as Prompt 2 Task C names them):

  retrodiction  {"type": "retrodiction", "placements": {"<entry name>": "1st" | 2 | "finalist" | "none", ...}}
                A bare {"<entry name>": <placement>} mapping (Prompt 2 Task C) is read as retrodiction.
  detection     {"type": "detection", "seat": "S6", "items": [ids...], "positives": [ids...]}
                (S6 planted duplicates, S7 planted fatal flaws, S13 planted fabricated citations)
  estimate      {"type": "estimate", "seat": "S9", "actuals": {"<id>": hours, ...}}
  probability   {"type": "probability", "seat": "S10", "outcomes": {"<id>": 0 | 1, ...}}
  pick          {"type": "pick", "seat": "S14", "top3": [ids...]}

Optional "seat" must match the caller's seat. Optional "pass_rule" overrides the default
thresholds from Part 8.2 (keys: min_recall, max_false_positives, max_mdape, max_brier).

Expected answers (the `answers` string is JSON):
  retrodiction  ["best entry", "second", ...]  or {"ranking": [...], "naive_ranking": [...]}
                or {"<entry name>": rank, ...}
  detection     ["<flagged id>", ...]  or {"flagged": [...]}
  estimate      {"<id>": hours, ...}
  probability   {"<id>": p, ...}
  pick          "<id>"  or {"pick": "<id>"}

Local use:  python client/score.py --keys client/keys/keys_evt.json --answers answers.json
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import statistics
from pathlib import Path

# ----------------------------------------------------------------------------- metrics


def recall(flagged, positives) -> float | None:
    positives = set(positives)
    if not positives:
        return None
    return len(set(flagged) & positives) / len(positives)


def false_positive_rate(flagged, positives, universe) -> float | None:
    negatives = set(universe) - set(positives)
    if not negatives:
        return None
    return len(set(flagged) & negatives) / len(negatives)


def brier_score(probabilities: dict, outcomes: dict) -> float:
    """Mean squared error between predicted probabilities and 0/1 outcomes."""
    missing = [k for k in outcomes if k not in probabilities]
    if missing:
        raise ValueError(f"{len(missing)} item(s) have no probability")
    total = 0.0
    for k, o in outcomes.items():
        p = float(probabilities[k])
        if not 0.0 <= p <= 1.0:
            raise ValueError("probabilities must be between 0 and 1")
        total += (p - float(o)) ** 2
    return total / len(outcomes)


def average_ranks(values: dict) -> dict:
    """Rank values ascending (1 = smallest); ties get the average of their positions."""
    ordered = sorted(values, key=lambda k: values[k])
    ranks, i = {}, 0
    while i < len(ordered):
        j = i
        while j + 1 < len(ordered) and values[ordered[j + 1]] == values[ordered[i]]:
            j += 1
        for k in ordered[i:j + 1]:
            ranks[k] = (i + j + 2) / 2
        i = j + 1
    return ranks


def spearman_rho(predicted: dict, real: dict) -> float | None:
    """Spearman's rank correlation over the shared keys (ties handled by average ranks)."""
    keys = [k for k in real if k in predicted]
    if len(keys) < 2:
        return None
    a = average_ranks({k: predicted[k] for k in keys})
    b = average_ranks({k: real[k] for k in keys})
    ma, mb = statistics.fmean(a.values()), statistics.fmean(b.values())
    cov = sum((a[k] - ma) * (b[k] - mb) for k in keys)
    va = sum((a[k] - ma) ** 2 for k in keys)
    vb = sum((b[k] - mb) ** 2 for k in keys)
    if va == 0 or vb == 0:
        return None
    return cov / math.sqrt(va * vb)


def certain_top_k(ranks: dict, k: int = 3) -> set:
    """Entries that are in the top k however ties break: (entries strictly better) + (tie group size) <= k.
    Uses positions, never the numbers given to placement groups."""
    return {x for x, v in ranks.items()
            if sum(1 for w in ranks.values() if w < v) + sum(1 for w in ranks.values() if w == v) <= k}


def top_k_inclusion(ranks: dict, k: int = 3) -> dict:
    """Probability that each entry is in the top k when ties break at random."""
    out = {}
    for x, v in ranks.items():
        better = sum(1 for w in ranks.values() if w < v)
        group = sum(1 for w in ranks.values() if w == v)
        out[x] = 1.0 if better + group <= k else max(0, k - better) / group
    return out


def top_k_hit_rate(predicted: dict, real: dict, k: int = 3) -> float | None:
    """Expected share of the real (certain) top-k that the prediction puts in its top k. Ranks: 1 = best.
    Ties in the prediction get a fair share of the remaining slots, so ties never help."""
    keys = [x for x in real if x in predicted]
    real_top = certain_top_k({x: real[x] for x in keys}, k)
    if not real_top:
        return None
    p = top_k_inclusion({x: predicted[x] for x in keys}, k)
    return sum(p[x] for x in real_top) / min(k, len(real_top))


def pairwise_accuracy(predicted: dict, real: dict) -> float | None:
    """Share of pairs with different real ranks that the prediction orders correctly (ties = 0.5)."""
    keys = [x for x in real if x in predicted]
    total = agree = 0.0
    for x, y in itertools.combinations(keys, 2):
        if real[x] == real[y]:
            continue
        total += 1
        dp = predicted[x] - predicted[y]
        if dp == 0:
            agree += 0.5
        elif (dp < 0) == (real[x] < real[y]):
            agree += 1
    return agree / total if total else None


def median_abs_pct_error(estimates: dict, actuals: dict) -> float:
    missing = [k for k in actuals if k not in estimates]
    if missing:
        raise ValueError(f"{len(missing)} item(s) have no estimate")
    errors = [abs(float(estimates[k]) - float(v)) / abs(float(v)) for k, v in actuals.items() if float(v) != 0]
    if not errors:
        raise ValueError("no non-zero actual values to compare against")
    return statistics.median(errors)


# ----------------------------------------------------------------------------- placements and rankings

_ORDINAL = re.compile(r"^\s*(\d+)\s*(st|nd|rd|th)?(\s+place)?\s*$", re.I)


def normalize_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(name).lower())


def ranks_from_placements(placements: dict) -> dict:
    """Map placements to numeric ranks (1 = best). Numbered places keep their number; then
    finalist, then sponsor prize / honorable mention, then no placement (each group tied)."""
    numbered, labels = {}, {}
    for name, value in placements.items():
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            numbered[name] = float(value)
            continue
        text = str(value).strip().lower()
        m = _ORDINAL.match(text)
        if m:
            numbered[name] = float(m.group(1))
        elif text in ("winner", "grand prize", "first", "1st place"):
            numbered[name] = 1.0
        else:
            labels[name] = text
    base = max(numbered.values(), default=0.0)
    groups = [("finalist",), ("sponsor", "hm", "honorable mention", "honourable mention", "sponsor prize")]
    ranks = dict(numbered)
    for name, text in labels.items():
        if any(text.startswith(g) for g in groups[0]):
            ranks[name] = base + 1
        elif any(text.startswith(g) for g in groups[1]):
            ranks[name] = base + 2
        else:  # "none", "no placement", unknown labels
            ranks[name] = base + 3
    return ranks


def parse_ranking(answer) -> dict:
    """Accept a best-first list, {"ranking": [...]}, or {name: rank}. Returns {name: rank}."""
    if isinstance(answer, dict) and isinstance(answer.get("ranking"), list):
        answer = answer["ranking"]
    if isinstance(answer, list):
        return {str(name): float(i + 1) for i, name in enumerate(answer)}
    if isinstance(answer, dict):
        return {str(k): float(v) for k, v in answer.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
    raise ValueError("ranking must be a list (best first) or an object of name -> rank")


def _align(pred: dict, real: dict) -> tuple[dict, dict, int]:
    """Match names case- and punctuation-insensitively. Returns aligned dicts and unmatched count."""
    real_n = {normalize_name(k): v for k, v in real.items()}
    pred_n = {}
    unmatched = 0
    for k, v in pred.items():
        nk = normalize_name(k)
        if nk in real_n:
            pred_n[nk] = v
        else:
            unmatched += 1
    return pred_n, real_n, unmatched


def retrodiction_metrics(pred: dict, real: dict) -> dict:
    p, r, unmatched = _align(pred, real)
    n, ranked = len(r), len(p)
    last = max(p.values(), default=0.0) + 1
    p = {x: p.get(x, last) for x in r}  # entries the answer left out count as tied for last
    real_top = len(certain_top_k(r, 3))
    expected_top3 = (3 * real_top / n) / min(3, real_top) if n and real_top else None
    return {
        "entries_in_key": n,
        "entries_ranked": ranked,
        "entries_unranked_counted_last": n - ranked,
        "unmatched_names": unmatched,
        "top3_hit_rate": top_k_hit_rate(p, r, 3),
        "spearman_rho": spearman_rho(p, r),
        "pairwise_accuracy": pairwise_accuracy(p, r),
        "random_baseline": {"top3_hit_rate": expected_top3, "spearman_rho": 0.0, "pairwise_accuracy": 0.5},
    }


# ----------------------------------------------------------------------------- cert_score backend

class CertError(Exception):
    """Errors whose message is safe to return to the session (no key contents)."""


SEAT_NAMES = {
    "S1": "bottleneck-mathematician", "S2": "paper-translator", "S3": "mechanism-importer",
    "S4": "domain-insider", "S5": "reverse-engineer", "S6": "prior-art-hunter", "S7": "red-team",
    "S8": "judge-simulator", "S9": "realist", "S10": "glue-master", "S11": "demo-engineer",
    "S12": "kill-scope", "S13": "evidence-auditor", "S14": "principal-engineer",
    "P2": "meta-reviewer", "U1": "cold-reader",
}
# Part 8.2 starting thresholds, by key type and seat
DEFAULT_PASS = {
    ("detection", "S6"): {"min_recall": 0.8, "max_false_positives": 1},
    ("detection", "S7"): {"min_recall": 0.8},
    ("detection", "S13"): {"min_recall": 0.8, "max_false_positives": 2},
    ("estimate", "S9"): {"max_mdape": 0.30},
    ("probability", "S10"): {"max_brier": 0.20},
}
_TEST_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,99}$")


SEAT_DISPLAY = {  # agent display names (agents/seats/*.md `name`), normalized
    "S2": "paper-to-proof-translator", "S7": "red-team-bench", "S9": "48-hour-realist", "S12": "kill-scope-commander",
}


def seat_code(seat: str) -> str:
    """Seat code (S6) from a code, a file stem (prior-art-hunter) or a display name (Prior-Art Hunter)."""
    s = re.sub(r"\(.*?\)", "", str(seat)).strip()  # "Prior-Art Hunter (bulk-crawl variant)" -> "Prior-Art Hunter"
    if s.upper() in SEAT_NAMES:
        return s.upper()
    norm = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    names = sorted(list(SEAT_DISPLAY.items()) + list(SEAT_NAMES.items()), key=lambda cn: -len(cn[1]))
    for code, name in names:
        if norm == name or norm.startswith(name + "-"):  # bench variants: prior-art-hunter-bulk
            return code
    return str(seat).strip()


def load_key(keys_dir: Path, test_id: str) -> dict:
    if not _TEST_ID.match(test_id or ""):
        raise CertError("test_id must be 1-100 characters: letters, digits, '.', '_' or '-'")
    for candidate in (keys_dir / f"{test_id}.json", keys_dir / f"keys_{test_id}.json"):
        if candidate.is_file():
            data = json.loads(candidate.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "type" not in data and "placements" not in data:
                data = {"type": "retrodiction", "placements": data}  # Prompt 2 Task C format
            if "placements" in data and "type" not in data:
                data["type"] = "retrodiction"
            return data
    raise CertError(f"no answer key is registered for test_id '{test_id}'")


def _passes(rule: dict, metrics: dict) -> bool | None:
    if not rule:
        return None
    checks = []
    if "min_recall" in rule:
        checks.append(metrics.get("recall") is not None and metrics["recall"] >= rule["min_recall"])
    if "max_false_positives" in rule:
        checks.append(metrics.get("false_positives", 0) <= rule["max_false_positives"])
    if "max_mdape" in rule:
        checks.append(metrics.get("median_abs_pct_error") is not None and metrics["median_abs_pct_error"] <= rule["max_mdape"])
    if "max_brier" in rule:
        checks.append(metrics.get("brier") is not None and metrics["brier"] <= rule["max_brier"])
    return all(checks) if checks else None


def score_cert(action: str, seat: str, test_id: str, answers: str, keys_dir: Path) -> dict:
    """Score one certification attempt. Returns {"metrics": ..., "pass": ...} or {"error": ...}."""
    try:
        if action not in ("gauntlet", "retrodiction"):
            raise CertError("action must be 'gauntlet' or 'retrodiction'")
        key = load_key(Path(keys_dir), test_id)
        if key.get("type") != "retrodiction" and not key.get("seat"):
            raise CertError(f"the key for test '{test_id}' does not name its seat; the client will not score it")
        key_seat = seat_code(key.get("seat", "S8"))  # thresholds follow the key's seat, not the caller's spelling
        if seat_code(seat) != key_seat:
            raise CertError(f"test '{test_id}' is not a test for seat '{seat}'")
        code = key_seat
        try:
            answer = json.loads(answers) if isinstance(answers, str) else answers
        except json.JSONDecodeError as e:
            raise CertError(f"answers is not valid JSON (line {e.lineno}, column {e.colno})") from None
        kind = key.get("type")
        if action == "retrodiction" and kind != "retrodiction":
            raise CertError(f"test '{test_id}' is a gauntlet, not a retrodiction set")

        result = {"action": action, "seat": code, "test_id": test_id, "type": kind}
        if kind == "retrodiction":
            real = ranks_from_placements(key["placements"])
            metrics = retrodiction_metrics(parse_ranking(answer), real)
            naive = answer.get("naive_ranking") if isinstance(answer, dict) else None
            if naive is not None:
                nm = retrodiction_metrics(parse_ranking(naive), real)
                metrics["naive_baseline"] = {k: nm[k] for k in ("top3_hit_rate", "spearman_rho", "pairwise_accuracy")}
            pa, rho = metrics["pairwise_accuracy"], metrics["spearman_rho"]
            metrics["beats_random"] = None if pa is None or rho is None else (pa > 0.5 and rho > 0)
            if "naive_baseline" in metrics and pa is not None and rho is not None:
                nb = metrics["naive_baseline"]
                metrics["beats_naive"] = (nb["pairwise_accuracy"] is not None and nb["spearman_rho"] is not None
                                          and pa > nb["pairwise_accuracy"] and rho > nb["spearman_rho"])
            else:
                metrics["beats_naive"] = None
            result["metrics"] = metrics
            result["pass"] = None  # certification status needs >= 2 of 3 held-out events (Part 8.3)
            result["note"] = "Per-event result. Certified = beats both baselines on >= 2 of 3 held-out events."
        elif kind == "detection":
            flagged = answer.get("flagged") if isinstance(answer, dict) else answer
            if not isinstance(flagged, list):
                raise CertError("detection answers must be a list of flagged ids or {\"flagged\": [...]}")
            flagged = {str(x) for x in flagged}
            items, positives = {str(x) for x in key["items"]}, {str(x) for x in key["positives"]}
            tp, fp = len(flagged & positives), len(flagged & (items - positives))
            result["metrics"] = {
                "items": len(items), "flagged": len(flagged & items),
                "true_positives": tp, "false_positives": fp, "false_negatives": len(positives) - tp,
                "recall": recall(flagged, positives),
                "false_positive_rate": false_positive_rate(flagged, positives, items),
                "unknown_ids_flagged": len(flagged - items),
            }
        elif kind == "estimate":
            if not isinstance(answer, dict):
                raise CertError("estimate answers must be an object of id -> estimate")
            try:
                mdape = median_abs_pct_error({str(k): v for k, v in answer.items()}, {str(k): v for k, v in key["actuals"].items()})
            except ValueError as e:
                raise CertError(str(e)) from None
            result["metrics"] = {"items": len(key["actuals"]), "median_abs_pct_error": mdape}
        elif kind == "probability":
            if not isinstance(answer, dict):
                raise CertError("probability answers must be an object of id -> probability")
            try:
                b = brier_score({str(k): v for k, v in answer.items()}, {str(k): v for k, v in key["outcomes"].items()})
            except ValueError as e:
                raise CertError(str(e)) from None
            result["metrics"] = {"items": len(key["outcomes"]), "brier": b}
        elif kind == "pick":
            pick = answer.get("pick") if isinstance(answer, dict) else answer
            result["metrics"] = {"pick_in_real_top3": str(pick) in {str(x) for x in key["top3"]}}
            result["pass"] = result["metrics"]["pick_in_real_top3"]
        else:
            raise CertError(f"test '{test_id}' has a type the client cannot score; score it by hand")

        if "pass" not in result:
            rule = key.get("pass_rule") or DEFAULT_PASS.get((kind, code), {"min_recall": 0.8} if kind == "detection" else {})
            result["pass"] = _passes(rule, result["metrics"])
        return result
    except CertError as e:
        return {"error": str(e), "action": action, "seat": seat, "test_id": test_id}
    except (KeyError, TypeError, ValueError) as e:
        return {"error": f"could not score this attempt ({type(e).__name__}); check the answers format",
                "action": action, "seat": seat, "test_id": test_id}


def main() -> None:
    ap = argparse.ArgumentParser(description="Score answers against a local key file (never upload keys).")
    ap.add_argument("--keys", required=True, type=Path)
    ap.add_argument("--answers", required=True, type=Path)
    ap.add_argument("--seat", default="")
    ap.add_argument("--action", choices=["gauntlet", "retrodiction"], default=None)
    args = ap.parse_args()
    key_dir, test_id = args.keys.parent, args.keys.stem
    key = load_key(key_dir, test_id)
    action = args.action or ("retrodiction" if key.get("type") == "retrodiction" else "gauntlet")
    seat = args.seat or key.get("seat", "S8" if action == "retrodiction" else "")
    out = score_cert(action, seat, test_id, args.answers.read_text(encoding="utf-8"), key_dir)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
