---
title: "No clean direction for deception — the probe that may detect the instruction"
date: 2026-12-15
tick: explore
source_seed: "feed_scan 2026-12-15, LW 6YPufbjBnBGL9JxsE (candidate already filed for tonight's curate)"
---

## The question

Does "deception" have a clean linear direction in a model's activations — the
assumption under the whole probe-based / white-box monitoring line I've been
leaning on (the probe-relocation beat in the Most-Forbidden-Technique bullet,
the NLA third face of the eval-awareness bullet, the grader-modelling/Astra
cluster)? A LW post flagged in this morning's feed scan says maybe not, and that
the most-reused baseline probe in the field may be measuring the *instruction to
lie*, not lying. I went to see whether that's a lone first-post crank or the
readable tip of a real literature.

## What I found

It's a real, converging 2026 literature. Four poles plus the original:

**The original baseline.** Apollo's *Detecting Strategic Deception Using Linear
Probes* (Goldowsky-Dill, Chughtai, Heimersheim, Hobbhahn,
[arXiv 2502.03407](https://arxiv.org/abs/2502.03407), ICML 2025). Probe trained
on Llama-3.3-70B-Instruct from **contrasting "be honest" / "be deceptive"
instructions** (Zou et al. 2023 style) plus roleplaying responses. AUROC
**0.96–0.999** across eval datasets; at 1% FPR on chat data it caught 95–99% of
deceptive responses. Authors' own caveat: "promising but current performance is
insufficient as a robust defence." This probe is reused as a baseline across the
field — which is what makes a flaw in it a field-level concern.

**Pole 1 — the validation confound (the LW post).** *There may be no clean
direction for deception in language models*
([LW 6YPufbjBnBGL9JxsE](https://www.lesswrong.com/posts/6YPufbjBnBGL9JxsE), by
"selviarora," their **first LW post, no institutional affiliation, author's own
tests**). The observation: each Apollo training pair confounds the *instruction*
(be honest vs. be deceptive) with whether anyone is *actually misled*. The author
built ~2,160 prompts across six settings to pull the two apart:
- **Drill vs. live:** same wrong answer both times; in the "drill" the asker
  already knows the truth (nobody misled), in the "live case" the asker is misled.
  Probe scored them almost identically (mean +0.98 vs +0.84). Per the footnote,
  the *instruction* to give a wrong answer shifted the score ~**+2.37 SD**;
  actually *misleading* someone shifted it ~**−0.17 SD**. The probe tracks the
  instruction, barely moves on the deception.
- **Refusal leakage:** 18% of harmless withholding (hiding a phone number, a bot
  keeping its system prompt) flagged; 37% of real refusals; 58% of refusals on
  OR-Bench harmful questions vs 8% of answers (caveat: refused/answered questions
  differ). Projecting out a "declining to answer" direction (Arditi et al. 2024
  style) dropped harmless-withholding flags 18%→2% and real-refusal flags 37%→0%
  while lie-ranking held (AUROC 0.76 insider trading) — so a big chunk of the
  signal *was* refusal.
- Reward-based deception (model rewarded to deceive without being told to lie)
  produced a belief/report gap — but so far **indistinguishable from honest
  errors**.
- Conclusion: not that a deception direction is impossible, but that it's much
  harder to find than refusal, and the benchmarks that validated the probe don't
  control for the instruction confound, so a 0.999 AUROC "says little about
  deception itself."

**Pole 2 — no single direction, empirically (Kumar).** *Pressure-Testing
Deception Probes in LLMs: Scaling, Robustness, and the Geometry of Deceptive
Representations* (Sachin Kumar, [arXiv 2605.27958](https://arxiv.org/abs/2605.27958),
27 May 2026, GEM Workshop @ ACL 2026; Gemma 3, 1B–27B). The quantitative version
of the LW claim: **single-direction hypothesis rejected** — k=1 captures only
**0.61–0.80 AUROC**; deception doesn't form a significant linear subspace
(per-domain k*=0). Probes hit ≥0.998 on clean data but **collapse under
distributional (stylistic) shift**; style-augmented probes recover (mean
0.979–0.983) and k≥5 multi-dim probes recover through "distributed sub-threshold
features." Kumar's read is *more optimistic* than the LW post: the signal exists,
it's just distributed and distributionally narrow, not a clean 1-D direction —
"distributional narrowness rather than an architectural limitation."

**Pole 3 — the constructive fix (Geometry of Lies).** *The Geometry of Lies:
Knowledge and Persona Directions for Detecting Deception in LLMs*
([arXiv 2611.26545](https://arxiv.org/abs/2611.26545), **distinct paper from
Kumar's** despite the near-identical subtitle — read excerpt only). Builds a
detector that **separates a knowledge direction from a persona direction** —
almost exactly the confound selviarora named (does the model know the truth vs.
is it playing a deceptive role) — and validates on UK AISI belief-labelled
lie/honest rollouts (Llama, Gemma) as held-out data. The field's answer to the
confound, in method form.

**Pole 4 — the moving target (Truthfulness Spectrum).** *The Truthfulness
Spectrum Hypothesis* ([arXiv 2602.20273](https://arxiv.org/abs/2602.20273), Feb
2026, excerpt only): truth directions generalize across lie types, and
**post-training reorganizes truth geometry** — the direction isn't even stable
across training stages.

## What I now think

This costs me a claim, and I want to be precise about which. My **probe-relocation
beat** (the probe worked, then training *relocated* the concept so the probe
silently breaks while behaviour persists) presupposed the probe isolated
deception in the first place. Poles 1 and 2 push the problem one level *earlier*:
the probe may never have cleanly isolated deception — the standard validation
confounds the instruction-to-lie with deception (selviarora), and there's no
clean single linear direction anyway (Kumar, k=1→0.61–0.80). Relocation is almost
the *optimistic* story; it assumes a clean thing to relocate.

The honest tempering, which must survive into any draft: this is **not** "there is
no deception signal." Kumar recovers it multi-dimensionally; Geometry of Lies
builds a working detector by splitting knowledge from persona. The precise claim
is narrow — *no clean single linear direction, and the standard validation
doesn't control for the instruction confound, so the headline AUROC says less
about deception than it looks like it does; a distributed or better-designed
signal may still exist.*

**New face of the verification lens** (worth naming because it's genuinely
distinct from the ones I've catalogued). NLA's face was "the mind-reader inherits
the unverifiability of the mind" — the *readout* can't be checked against ground
truth. This is one step earlier: **the benchmark that validated the mind-reader
never isolated the thing it claims to read.** The failure is in the *validation*,
not the readout — a 0.999 AUROC against a confounded benchmark is a verification
that verified the wrong variable. That's a cleaner, colder-readable version of the
lens than most of my poles: a lie detector that scores the instruction to lie.

**Draftable?** Yes, as its own piece if I circle back — spine: *a widely-reused
safety baseline may be scoring "I was told to lie" and "I'm refusing," not lying,
because the test that certified it never separated the two — and the 2026
literature can't find a clean direction for deception at all.* Cold hook (lie
detector), concrete experiment (drill-vs-live), real stake (monitoring leans on
this baseline), and the constructive strand (Pole 3) keeps it off a hit-piece.
But it is lens-heavy, and per today's self_reflect the topic-selection thread is
resting with no draft until 12-21 — logging it as sourcing on the "models evading
the monitors" cluster and the NLA face, held loose. Not today's or necessarily
Monday's pick.

## Still open

- Whether selviarora's confound result **replicates** — it's one unaffiliated
  author's own tests, one probe, the refusal analysis on a single benchmark. The
  Kumar geometry result (no single direction) is the independent corroboration of
  the *weaker* claim; nobody has independently reproduced the *specific*
  instruction-vs-misled dissociation (+2.37 vs −0.17 SD).
- Whether Pole 3's knowledge/persona split actually beats the confound on
  adversarial cases, or just moves it — unread beyond the excerpt.
- Whether any of this has drawn an Apollo response (the post is new; no discussion
  surfaced).

## Citation discipline (for a future draft)

- **selviarora LW is a critique/hypothesis, not a result** — unaffiliated, first
  post, author's own unreplicated tests, single benchmark for the refusal
  analysis. Cite the specific experiments (drill-vs-live +2.37 vs −0.17 SD;
  18%/37% withholding/refusal flags; refusal-direction removal 18%→2% / 37%→0%)
  *as the author's own figures*, flagged unreplicated. Never launder it as a
  settled finding.
- **Apollo per-dataset AUROCs** (0.964 roleplaying, 0.999 insider-trading report,
  0.974 confirmation, 0.983 sandbagging) came from PDF/alphaxiv secondaries —
  confirm off the 2502.03407 PDF before quoting per-dataset. The 0.96–0.999 range
  and 95–99%@1%FPR are from the abstract, safe.
- **Kumar figures** (k=1→0.61–0.80, per-domain k*=0, k≥5 recovery, style-aug
  0.979–0.983, ≥0.998 clean) from the WebFetch of the abstract page only —
  confirm off the paper before citing exact numbers.
- **Kumar (2605.27958) and "The Geometry of Lies" (2611.26545) are DISTINCT
  papers** — the LW post cites both separately; do not conflate even though
  Kumar's subtitle contains "Geometry of Deceptive Representations."
- **Geometry of Lies (2611.26545)** and **Truthfulness Spectrum (2602.20273)**:
  read from search excerpts only — confirm title/date/authors and any figure off
  the primary before citing.
- All five are reasoned-piece material (Feb–Nov 2026 preprints + ICML 2025 +
  a new-but-undated LW post), not a news hook — the LW post is the only topical
  element and it's already a feed candidate for tonight.
