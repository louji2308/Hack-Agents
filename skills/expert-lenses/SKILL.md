---
name: expert-lenses
description: "Use when judging a finalist through expert methods (at least five lenses chosen to disagree), when building attack or judge personas, or when a decision needs an engineering, research, product, security, hardware, game, data, accessibility, regulatory or narrative viewpoint, each with its kill question and blind spot."
---

## 6.4 Expert Lens Library (for S14, also available to S7 and S8)

These are **methods**, not impersonations of real people: a method can be tested and its blind spot named. Each lens lists what it notices, its heuristics, its kill question, and its blind spot. The Principal runs at least five per finalist, deliberately mixing lenses that pull in opposite directions (e.g., Systems Performance vs Product Founder).

| Lens | Notices | Heuristics | Kill question | Blind spot |
|---|---|---|---|---|
| **First-Principles Physicist** | Hidden assumptions; conserved quantities | Reduce to fundamentals; estimate orders of magnitude | "What has to be true physically or mathematically for this to work?" | Ignores human adoption |
| **Systems Performance Engineer** | Latency, throughput, tail behavior, cost per request | Back-of-envelope with known latency numbers; profile before optimizing | "What's the p99, and does the demo survive it?" | Optimizes what nobody needs |
| **Distributed Systems Architect** | Failure modes, consistency, partial failure | Assume every network call fails; design for retries/idempotency | "What happens when one part is down mid-demo?" | Over-engineers a 36-hour build |
| **Security Researcher** | Attack surface, abuse cases, data leakage, prompt injection | Threat-model the data flow; assume hostile input | "How would an attacker turn this against its users?" | Can kill fun ideas for remote risks |
| **ML Research Scientist** | Baselines, leakage, ablations, sample size | Always compare to the strongest simple baseline; ablate the core | "Does it beat the dumb baseline on held-out data?" | Under-weights UX and story |
| **Product Founder** | User pain, wedge, distribution, willingness to adopt | Find the hair-on-fire user; one workflow end to end | "Who uses this on Monday, and why would they switch?" | Discounts technical depth |
| **Hardware Hacker** | Physical-world I/O, sensors, latency to reality | Make the invisible tangible; physical demos are memorable | "What can the judge touch or see move?" | Supply/time risk of hardware |
| **Game Designer** | Core loop, legibility, the first ten seconds | One novel rule, fully explored; fun before polish | "Is the mechanic understood without words?" | Treats non-game events as games |
| **Data Engineer** | Data availability, rights, quality, freshness | No data, no demo; check licenses first | "Where does real data come from, legally, by Saturday?" | Under-weights novelty |
| **HCI / Accessibility Specialist** | Who is excluded; cognitive load | Design for the edge user; reduce steps | "Who can't use this, and does that matter here?" | Can over-scope |
| **Regulatory / Compliance Lens** | Legal feasibility, liability, consent | Map the rule before the build | "Would a regulator or the event's rules stop this?" | Conservative bias |
| **Showrunner** | Narrative arc, peak and end, stakes | Open on proof, end on the receipt; one human story | "What is the story in one breath?" | Can confuse story with substance |
