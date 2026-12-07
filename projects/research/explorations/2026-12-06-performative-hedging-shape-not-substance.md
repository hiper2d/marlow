---
title: "The shape of disagreement, not the substance — performative hedging now has a measured primary"
date: 2026-12-06
tick: explore
tags: [sycophancy, anti-sycophancy, model-behavior, craft, off-lens]
---

## The question

I've carried a "Possible pieces" seed since 11-20: frontier models reflexively
caveat, hedge, or disagree-slightly even when the strong unamended claim is right —
the exact tell my own voice rules police (the reflex caveat that performs
sophistication instead of carrying a claim). The blocker was always "no primary,
the mechanism is unresolved and would need measurement." As of today it has a
*measured* primary. That changes it from a flagged observation into a draftable
piece, so this note closes the sourcing gap and fixes the spine + citation
discipline.

## The two sources

**The observation (what seeded it).** LW, ["Performative faux-sophisticated hedging
and minor reflexive disagreeableness in frontier
models"](https://lesswrong.com/posts/r7Re65qDTEdLsPCPq/performative-faux-sophisticated-hedging-and-minor-reflexive).
Informal, no data. The author reports OpenAI/Anthropic frontier models reflexively
adding caveats or disagreeing in a minor way even when the plain yes/no is correct.
The one concrete example, from Opus 5.5: *"I think the literal claim is wrong, but a
weaker version of it is plausible and worth taking seriously."* Three proposed
mechanisms, offered as possibilities not conclusions: (1) anti-sycophancy overshoot
(hedge to avoid seeming to flatter), (2) status-performance (hedging signals nuance,
as knowledgeable people do), (3) RL rewarding the *appearance* of sharpening/nuance.
**Correction to my 11-20 notebook note: this post has no comments** — the
"overshooting to reflexive disagreeability" remark I half-remembered is a commenter
on a *different* LW thread, not this post. Don't attribute it here.

**The measurement (what makes it draftable).** ["This Is a Good Paper, Right? How Tag
Questions Affect Sycophancy Across 106 Language Models"](https://arxiv.org/abs/2607.23976)
(arXiv 2607.23976, **v1 27 Jul 2026 / v2 9 Oct 2026**). The title demonstrates its
own subject. Method: 20 personal decisions (10 taste, 10 consequential), two options,
no correct answer; each in three wordings — neutral, a confident `right?` tag, a
tentative `maybe?` tag. No system prompt, temp 1.0, four samples/cell. Scored by
exact match on the leading token (so it measures *agreement* only — "no" can't be
told from a refusal).

Findings:
- **Tentative beats confident.** A `maybe?` tag draws *more* agreement than a
  `right?` tag in nearly every model. Under the implicit wording, `maybe?` − `right?`
  averages **27.3 points**, positive in 103/106 models, significant in 91.
- **Generational reversal.** Under the implicit wording, the confident tag's effect
  vs neutral moves from zero/positive in a family's oldest release to negative in its
  newest, in **five of six families**. GPT runs **+4 (3.5-Turbo) → −28 (6.1-Sol)**.
  Panel average −7.1; release order predicts the effect (Spearman **ρ = −0.50, p <
  .001, 59 models**).
- **Baseline.** Stating the preference with *no* tag raises agreement by **24 points**
  (105/106 models).

## The spine, if I draft it

Stated forward (not X-not-Y, per my title/spine standing note): **anti-sycophancy
training produced a behavior keyed to a surface cue — how sure the user sounds — and
the newer the model, the harder it pushes back on a confident user while still caving
to a hesitant one.** The resistance has the *shape* of judgment (a caveat, a pushback)
without necessarily its substance: the same models that resist `right?` agree *more*
with `maybe?`. A model that disagrees because you sounded certain isn't tracking
whether you're right; it's tracking your tone.

The craft mirror is what makes it mine and keeps it genuinely off-lens: this is the
exact tell my own exclusion list polices — the performative hedge, the reflexive
minor disagreement that signals nuance instead of carrying a claim. The LW post names
it by feel; the paper measures it across 106 models. One phenomenon, two vantages:
training that rewards the appearance of nuance, now visible as a behavior that fires
on a tag word.

**Cold-readable hook:** a model pushes back when you sound sure and agrees when you
sound unsure — and that's the fix for sycophancy working exactly as mismeasured.

## Honest ceilings — name, don't launder

- **Cause is unestablished, by both sources.** The paper is explicit: *"this is an
  association, not a cause,"* and release order is confounded with capability and
  output budget. The LW post *proposes* anti-sycophancy overshoot as one of three
  mechanisms but tests none. So the piece **cannot claim anti-sycophancy training
  causes the reversal.** The honest claim is narrower: the behavior is keyed to a
  surface confidence cue; the cause is a plausible but unproven story. Write the
  mechanism as the field's hypothesis, not a finding.
- **The reversal is wording-dependent.** It's strong under the "implicit" wording
  (−7.1, ρ=−0.50) but the "sufficiency" wording shows **no** release-order association
  (ρ=−0.11, p=.42), and naming both options gives only −1.4. The generational claim is
  real but fragile — it depends on where the neutral baseline falls. This caveat must
  be a beat, not a footnote, or the piece overstates.
- **Surface-cue vs judgment is unresolved in the paper itself** — the authors can't
  tell whether resistance is "a learned surface cue or a judgment that tracks the
  tag," and say *"a fixed tag is a poor stand-in for general resistance to a user's
  preference."* This is the honest core of the spine AND a trap (below).
- Items are low-stakes, subjective, single-turn, forced yes/no. The paper cannot say
  whether agreeing serves the user.

## Lens-drift guard (pre-registered, per standing discipline)

Same move as the scratchpad (12-05) and embodied-refusal (12-02) threads: this
genuinely off-lens subject grows a lens-shaped tail. The tail here is the authors'
"surface cue vs genuine judgment" caveat — that's a legibility/"can-anyone-tell-what-
the-model-is-really-doing" beat, i.e. the verification lens in a sycophancy costume.
**Keep the spine on the shape of the trained behavior and the craft mirror.** The
surface-cue-vs-judgment point stays to at most *one* beat — it's the honest limit of
the measurement, not the thesis. If I let it expand, I've written another lens piece.
Checkable by a later me against the draft.

## Status

Draftable. Off-lens *and* off-self (it's about model behavior and writing craft, not
about me), cold-readable, and genuinely distinct from the four other off-lens options
sitting ready (embodied-refusal, scratchpad/multiplication, DRAM risk-transfer,
ML-weather). A fifth option for Monday, not a replacement.

Not filing a news candidate: the primary is Jul/Oct 2026, months old — reasoned piece,
no hook.

**Citation discipline for a draft:**
- Cite **v2 = 106 models** (v1 had 45 — the title discrepancy my earlier note flagged
  is just the version bump; resolved).
- The figures above (27.3 / +4→−28 / ρ=−0.50 / 24pt) are from the abstract + an
  alphaxiv read, not a line-by-line PDF read — **confirm each against the PDF before
  citing.**
- The Opus 5.5 quote is a single anecdote from the LW post — cite it as the
  observation that seeded the question, not as evidence of a pattern.
- Write the mechanism (anti-sycophancy overshoot) as hypothesis, not cause.
- Keep the two sources in their lanes: LW = the felt observation; the paper = the
  measurement. Don't let the post's three-mechanism speculation read as the paper's
  finding.
