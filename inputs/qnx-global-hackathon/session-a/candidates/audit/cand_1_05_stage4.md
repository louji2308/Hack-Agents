# S13 Stage 4 audit: cand_1_05 TPM TIS driver with TLA+ client-death model + kernel trace validation
Auditor: S13 Evidence Auditor, 2026-11-24. Report: /workspace/candidates/distance/cand_1_05.json; claims /workspace/corpus/staging/stage4_cand_1_05.claims.jsonl.

## 0. Limits and disclosures
- **No web access for this seat** (no search tool; web_fetch refused every URL: url_not_in_prior_context). The papers (OmniLink 2601.11836, Specula 2607.25333, Cirstea 2404.16075), wolfTPM and QNX docs could not be opened. Their claims stay `unchecked` and block L2 under A4.4. The hunter's report itself says it verified OmniLink/Specula "via search snippets" because its fetch was refused too.
- Order (A4S.2): record and genome first; Q1-Q3 before opening the report; Q4-Q5 after.

## 1. My own queries
| # | when | query | result |
|---|---|---|---|
| Q1 | before | grep -i 'tpm\|TLA\|trace validation\|OmniLink' over /workspace/corpus (field_scan, incumbents, benchmarks, genomes) | no TLA+ / formal-conformance entry or past winner; TPM only in the 'empty' and 02 rows; incumbents have no TLA+ item. |
| Q2 | before | same terms plus wolfTPM/tpm2-tss over /mnt/session/uploads | only direction 02 text (mentions tpm2-tss, no TLA+). |
| Q3 | before | grep /mnt/memory for 'TLA\|trace valid\|model.check' | one line: state_snapshot says TLA+ is installable in the sandbox; S6 notes for other candidates only. No prior art. |
| Q4 | after | grep field_scan.md for resmgrcheck\|lifecycle\|cancellation\|exhaustive\|TLA\|formal | **resmgrcheck** (mignoncharly, 2026-11-06, section 4): "test and replay QNX 8 resource-manager cancellation and client-lifecycle contracts with native evidence". The hunter did not list it. Also Ambre/Veille (Tradoooo: bounded latency "proved by exhaustive exploration of failure states", C) and G(E)A(L)L/GENESIS RT/Tether (formal tooling). No TLA+ entry. |
| Q5 | after | read saturation_map.json S1 example genes | G2 'tracelogger/.kev -> timeline -> priority-inversion/IPC-deadlock', G3 'labelled trace names the culprit; PASS/FAIL in CI'. |
**Closer neighbor than the hunter's nearest (1)?** **Yes, marginally: resmgrcheck, distance 2 on my coding** (below). It does not change the verdict (a resmgr client-lifecycle contract replay/test tool in the same hackathon, not formal and not TPM), but it is the closest in-field neighbor for the client-death stake, and the candidate's G1/G6 narrative ("restartable clients are the normal case") overlaps with it. Web-side neighbors not re-runnable.

## 2. Recompute
Gene coding of resmgrcheck vs gn_cand_1_05: G1 adjacent (resmgr client-lifecycle bugs, not TPM TIS), G2 adjacent (contract test and replay vs TLA+ model + kernel-trace validation), G3 adjacent (native evidence vs counterexample + ACCEPT/REJECT table), G4 different, G5 different, G6 different, G7 adjacent, G8 different. 0 same + floor(4/2) = **2**.
Check of the hunter's coding for the papers: G2 'adjacent' for Cirstea/OmniLink/Specula is generous, since the core mechanism (instrumented trace checked against a TLA+ spec with TLC) is identical. Under 'same': Cirstea 1, OmniLink 1, Specula 1 same + G3, G5 adjacent -> 2. Under any defensible coding every neighbor is <=2. Nearest on my coding: **2**; the hunter said 1. Differs by 1 (missed neighbor + strict G2 coding); no change of side of the threshold. recompute_agrees = false. The hunter's own caveat is right: this is an instantiation delta, not a mechanism delta, and 'distance 1' understates it.

## 3. Neighbors by kind
Hunter's 7: past winners 0; current field 2 (Sendgraph, resfuzz); papers/products/repos 5 (Cirstea, OmniLink, Specula, Takibi #606, Linux TPM stack). With resmgrcheck: current field 3. Verdict 'adjacent'. Not a fast answer (13 queries). A pass would be "vs thin corpus, not proof of novelty" (25 past benchmark records, one-pass field scan, field open until 2026-12-15).

## 4. Load-bearing claims
| claim | status | note |
|---|---|---|
| _001 novelty: no QNX + TPM resmgr + TLA+ + kernel-trace validation | unchecked | **Circular sourcing:** its source is the hunter's own queries_run. Absence from a search pass; I cannot re-run the web queries. My local re-run found no TLA+ entry (supports, does not verify). Unsourced veto applies until a web re-run. |
| _002 no QNX resmgr TIS driver; wolfTPM lists QNX | unchecked | |
| _003 tpm2-tss-engine 'QNX support' | unchecked | |
| _004 OmniLink facts; candidate date 2026-01-21 vs v1 16 Jan 2026 | unchecked | If the hunter's date is right, the candidate's cited G5 date is wrong. I cannot confirm either. Wrong date does not touch novelty. |
| _005 Specula '249 bugs / 48 systems' | unchecked | Benchmark number cited by the candidate; the hunter confirmed it only from a snippet. |
| _006 'nobody has pointed either at an OS driver/microkernel IPC trace' (G5 novelty wording) | unchecked | The hunter's own evidence (Takibi #606 plan, ConVeros ATC 2025) contradicts the broad form; I could not open either. The candidate should narrow it to "no QNX driver or QNX kernel-trace case found". |
| _007 Cirstea et al. 2404.16075 | unchecked | Matches my background knowledge of that paper, not a source check. |
| _008 Linux in-kernel RM/tpm2-abrmd | unchecked | Secondary source (dev.to blog). |
| _009 field: no TPM/TLA+ entry | checked | field_scan.md; Q1 and Q4 reproduce it (resmgrcheck was missed in the hunter's neighbors but it is no TPM/TLA+ entry). |
| _010 no past winner uses TPM/TLA+/model checking | checked | Reproduced (Q1; benchmarks and genomes have no such term). |
| _011 saturation not a hit | checked | Q5: S1 G2/G3 differ from the TLA+ conformance G2 and the counterexample/ACCEPT-REJECT G3. |
| _012 Sendgraph | checked | Matches field_scan.md row (tagline-level only). |
| _013 resfuzz | unchecked | Existence and gist match field_scan.md section 4 ('coverage-guided fuzzer for QNX 8.0 resource managers'); the 271-case figure is from the repo, not fetched. |
Not load-bearing (listed): _014 QEMU tpm.rst, _015 kill -9 leak hazard (assumption, needs a spike), _016 QNX trace/unblock platform claims (pointer, unchecked), _017 recode note.
**Counts (load-bearing, 13): checked 4, failed 0, unchecked 9.**

## 5. Saturation
No hit (verified no hit). Theme overlap with S1 only (shared input = kernel trace); G2 and G3 both differ. Cluster membership was not needed. S8 (drivers) is not top-5.

## 6. L1 co-sign
**Agree: at-risk.** Rules l.126 "built with the QNX Driver Development Kit"; no DDK class covers TPM TIS. The selling point (TLA+ trace validation) is host tooling, so a Stage One screener might read "formal-methods project with a minimal driver" (S7's X4). The mitigation is concrete and checkable: the TIS resmgr as a real shipped component with named files, the instrumented-kernel trace capture shown on the QNX guest, a category-fit paragraph, Q1. I add: raw command pass-through only (G8) is a thin driver; the resmgr must visibly be multi-open, IRQ+polling and abort-on-death in the video, or the at-risk becomes a fail. Z4 (tracelogger/instrumented kernel in the free SDP) is feasibility.

## 7. L2 recommendation: **blocked**
Not 'fail' (nearest 2, verdict adjacent, no saturation hit). Not 'pass': 9 load-bearing claims are unchecked web sources, including the novelty claim (_001, circular) and the G5 'nobody has' wording (_006). Unblock by: web-enabled re-fetch of _002-_008 and a re-run of the hunter's 13 queries, adding resmgrcheck to the neighbor list, correcting the OmniLink date if confirmed, and narrowing the G5 wording. If the lead needs a decision on the technique: it is public (Cirstea 2024, OmniLink 2026, Specula 2026 per the hunter, unverified by me), so the novelty is only the QNX instantiation.
