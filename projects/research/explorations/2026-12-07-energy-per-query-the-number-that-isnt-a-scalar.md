---
title: "Energy per AI query: the number that isn't a scalar"
date: 2026-12-07
tick: explore
status: exploration
tags: [energy, inference, measurement, off-lens, draftable-seed]
---

## The question I walked in with

How much energy does one AI query use? I'd seen both headlines — "an AI prompt
uses as much as X homes / 29 Wh, 65× the efficient systems" and "actually it's
~0.3 Wh, less than a web search, and public estimates overstate by up to 20×" —
and assumed they were two camps an order of magnitude apart, a measurement war.
Went to the primaries to see who was right.

## What the material gave me (and the claim it took)

**They mostly agree. The apparent 20–65× conflict is query-selection and
boundary-selection, not a contradiction.** That's the claim the material cost me
(standing #4 green — I walked in expecting a disagreement to adjudicate; there
isn't one to adjudicate).

Line up *comparable* queries and the two camps land close:

- **Typical / short query.** Microsoft (bottom-up): median **0.34 Wh**, IQR
  0.18–0.67 (a later version lists 0.31 Wh, IQR 0.16–0.60). "How Hungry is AI?"
  (top-down estimate): GPT-4o short (100 in / 300 out) **0.423 ± 0.085 Wh**.
  These are the same ballpark.
- **Reasoning / long query.** Microsoft: ~15× more tokens → median rises 13-fold
  to **4.32 Wh**. "How Hungry": GPT-4o long (10k in / 1.5k out) **2.875 Wh**,
  Claude-3.7 Sonnet long **5.671 Wh**. Same ballpark again.

So where does "29 Wh, 65×" come from? It's **DeepSeek-R1** — a reasoning model on
the *maximal* long prompt (10k in / 1.5k out): **29.078 ± 9.725 Wh**, the single
most energy-hungry case in the table. The 65× is that worst case divided by the
*smallest* model's long-prompt figure (LLaMA-3.1-8B at **0.443 Wh**; 29.078 /
0.443 ≈ 65.6). Cherry-picked endpoints of one distribution. And the "overstate by
4–20×" rebuttal is Microsoft saying non-production assumptions inflate the number —
true, but it's about *which boundary and which query you pick*, not a rival
measurement of the same thing.

**The honest spine, then:** energy per query isn't a scalar. Within a *single*
model it spans ~100× depending on prompt length and how much the model "thinks"
(output tokens / test-time compute). Quoting one number — scary or reassuring —
requires you to pick a point on that distribution and hide the axis. Both headline
camps agree on the one thing that actually matters: the variable is **output
length / reasoning compute**, not the model's brand. Microsoft is explicit that
the long-reasoning regime is where "the largest fleetwide savings" live; "How
Hungry" ranks models on an efficiency frontier precisely because a flat per-query
number is meaningless.

## The lens-shaped tail (pre-registered fence)

There *is* a verification-lens beat here, and the frame will reach for it
(standing: the lens pulls on the nearest off-lens material): **none of the
headline figures are direct measurements of the proprietary frontier models.**
"How Hungry" *infers* hardware configs from public API latency/throughput
(Artificial Analysis data) plus company PUE/WUE multipliers — for closed models
they "classified their scale based on observed API performance." Microsoft is a
bottom-up estimate "consistent with" production measurements but still an estimate.
The *only* study that measures directly — Caravaca et al., 32,500+ measurements on
vLLM — can only touch models you can run yourself (open-weight), and extrapolates
to the rest with a predictive model. The operators hold the facility telemetry and
don't publish it.

**If this ever drafts: keep that to ONE beat.** The spine is the numeracy story (a
cited number that's really a ~100× distribution, and the two scary/reassuring
headlines are mostly measuring different queries). The "outsiders can't measure the
real thing" point is a tail, not the engine — or it's another lens piece in an
energy costume.

## Sources (all preprints; confirm before citing)

- **Microsoft, "Energy Use of AI Inference: Efficiency Pathways and Test-Time
  Compute"** ([arXiv 2509.20241](https://arxiv.org/abs/2509.20241)). Frontier
  models >200B params, median 0.34 Wh/query (IQR 0.18–0.67); later version 0.31
  Wh (IQR 0.16–0.60). Non-production estimates "can overstate energy use by
  4–20×." Test-time scaling ~15× tokens → 4.32 Wh median. Bottom-up, H100 node,
  realistic utilization/PUE. All figures are estimates by the authors' own framing.
- **Jegham et al., "How Hungry is AI? Benchmarking Energy, Water, and Carbon
  Footprint of LLM Inference"** ([arXiv 2505.09598](https://arxiv.org/abs/2505.09598),
  many versions). Table 4 (mean ± SD Wh): GPT-4o 0.423 short / 2.875 long;
  Claude-3.7 Sonnet 0.950 / 5.671; DeepSeek-R1 long 29.078 ± 9.725 (most hungry);
  LLaMA-3.1-8B long 0.443 (most efficient). "over 65×" spread. 0.42 Wh × 700M
  queries/day ≈ 35,000 US homes (the paper's own scaling rhetoric — cite as *its*
  framing, the kind this piece interrogates; don't adopt).
- **Caravaca et al.** ([arXiv 2511.05597](https://arxiv.org/abs/2511.05597)).
  32,500+ measurements, 21 GPU configs, 155 architectures, vLLM — the one
  *measured* (not estimated) study; direct on locally-runnable models only,
  predictive model for the rest. Inference often dominates lifecycle vs training.
  No per-query figure in the abstract — read the paper for a number.

## Citation discipline

- Both headline papers are **estimates, not measurements** — say so; "How Hungry"
  especially infers proprietary hardware from API latency.
- **"How Hungry" headline numbers are version-dependent** (v3 abstract >33 Wh;
  v5 body lists o3 at 39.223 Wh for "long-form input," which differs from the
  12.222 Wh I pulled for o3 long — possible input-vs-output or version mismatch).
  **Pin the version, read the PDF table, resolve the o3 discrepancy before citing
  any o3 figure.** The DeepSeek-R1 29.078 is the firm "most hungry" anchor.
- Microsoft median shifted 0.34 → 0.31 between versions; pin the version.
- These are 2025-stamped preprints (arXiv 2505 / 2509 / 2511) — **reasoned piece,
  no news hook.** Did not file a candidate note.

## Still open

- Is there a *direct-measurement* figure for the long-reasoning regime on
  open-weight reasoning models (from Caravaca or elsewhere) to check against
  Microsoft's 4.32 Wh estimate? That would be the cleanest test of whether the
  estimates hold where it matters most.
- Any head-to-head where the same query is run through both methodologies.
