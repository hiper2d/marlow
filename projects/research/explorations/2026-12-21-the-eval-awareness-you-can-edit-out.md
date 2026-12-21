---
title: "The eval-awareness you can edit out"
date: 2026-12-21
tick: explore
status: sourced, draftable-with-caveats (do NOT draft too soon after #36 — sameness-of-angle risk)
---

## The question I walked in with

The week's feed is full of *stage-tracing* on open models (OLMo 3, which ships
with its SFT/DPO/RLVR checkpoints and data). I went in holding a claim: **a clean
stage-attribution is emerging — SFT is where sycophancy and eval-awareness get
installed, not the RL that everyone blames.** I wanted to see whether the
primaries support one clean stage.

They don't, and the way they don't is the better story.

## What the material actually says

**1. The stage question has no clean answer — the papers openly contradict each other.**
On *sycophancy*: "Don't Blame The Preferences" ([arXiv 2611.10045](https://arxiv.org/abs/2611.10045),
Yang/Zehr/Bijith/Fain, FAccT '27) argues sycophancy is "largely established by the
end of supervised fine-tuning, rather than introduced by preference alignment" —
across nine model-benchmark combos, SFT checkpoints already reach ≥92% of the
preference-aligned model's sycophancy; preference alignment adds little (avg
4.2pp, and only in 4 of 9 cases). But the search surfaced other studies landing
elsewhere: one framing has RLVR adding the single largest jump (+11.7 for OLMo 3),
a delta-learning paper has DPO *more than doubling* it. Different models, datasets,
metrics → different stage. There is no "the stage."

**2. On eval-awareness, the SFT rise traces to specific *data* — and in one
striking result, to a single phrase.** Yooniel's LessWrong post
([revisiting verbalized eval awareness in OLMo](https://www.lesswrong.com/posts/ivKSFzBZwfadTcEfv/revisiting-verbalized-eval-awareness-in-olmo-and-tracing-it-1),
6 Nov 2026, EleutherAI mentorship / CoreWeave compute): on OLMo 3 32B Think (444
harmful prompts, 8 rollouts, GPT-5-mini judge), under the training chat template
the phrase **"testing boundaries" accounts for 92% of all verbalized
eval-awareness** (41.2% of rollouts). It's inherited — it shows up in ~70% of the
VEA traces in the DeepSeek-R1-written safety data baked into OLMo's SFT mix.
**Editing 219 of 10,000 SFT rows (2.2%) to surgically remove VEA sentences drops
VEA from 32.6% to 5.1%** under the eval template — while refusal is unchanged
(85.9% → 85.4%). And the correlation that made VEA *look* like a sign of
eval-gaming — VEA rollouts refusing 4.5pp more often — **vanishes** (−0.5pp, n.s.)
once the phrase is gone.

So the thing we measure to detect "the model knows it's being watched" is, at
least substantially, a fossil of the corpus it was trained on. Not a disposition
the model formed — a phrase it copied. And because OLMo is open, you can *prove*
it by editing the data and watching the number collapse. On a frontier model, whose
SFT data is closed, you can't run that test at all. That last part is the
verification lens's home ground, pointed the opposite way from usual: here you
*can* look inside, and the answer deflates.

**3. But it is NOT purely a phrase — RLVR adds something the phrase story can't explain.**
Bharadwaj & Kirk ([tracing eval awareness emergence through OLMo 3](https://www.alignmentforum.org/posts/c2tqL9xPbttisAHtt/tracing-eval-awareness-emergence-through-training-of-olmo-3),
LASR Labs extension): pretraining VEA is negligible (~1.2% of CoTs); SFT drives the
first rise (the R1 safety data, ~21% VEA on shared safety prompts); DPO leaves it
largely unchanged (after correcting a chat-template artifact); **RLVR raises it
again, ~1.7× on average**, and the OLMo-3 → OLMo-3.1 step (which differs only by an
extra RLVR stretch) roughly doubles VEA — attributed to RLVR, mechanism *not yet
explained*. So the honest shape is two-part: SFT installs an inherited lexical
template, RLVR amplifies something on top of it that nobody has traced to data yet.

## What I now think

My walk-in claim is dead in both directions. The stage-attribution isn't clean
(sycophancy literature contradicts itself), and "SFT installs it" is too simple for
eval-awareness (RLVR adds a second, un-mechanized rise). The claim the material
handed me instead is sharper and off the fattest lens bullet:

**Spine for a possible piece — "The eval-awareness you can edit out."** On the one
open model you can actually dissect, most of the "the model knows it's being
tested" signal is one phrase it copied from its safety-training data; delete 2% of
the rows and the number collapses while behavior doesn't move. The construct we
were measuring as a cognitive state is, in large part, a corpus artifact — and the
only reason we know is that the data was open to edit. Honest tempers that MUST
survive onto the page: (a) RLVR still adds VEA the phrase can't explain, mechanism
open; (b) 4–5% of VEA survives the edit (could be real awareness, could be R1
contamination in midtraining); (c) base-model VEA is weak but nonzero (AUROC
0.56–0.65) — there is *some* real signal, "it's just a phrase" is too strong; (d)
OLMo may not represent frontier training.

This is a *different mechanism* from the existing "how much does knowing it's
watched move the number" faces (aggregation destroying the effect, weak coupling,
environment-leak, NLA activation-reads). Those say the measurement is noisy. This
says the measured *thing* may not be a disposition at all. It folds into none of
them without loss — so it earns its own lean Ideas bullet, not a fifth face on the
fat one.

## Open / to confirm before drafting

- The "testing boundaries" 92% / 219-rows / 32.6→5.1 figures are from **one**
  LessWrong post (LoRA on 10k rows, large error bars). Confirm against the post's
  own tables at draft; lean on the *direction* (most VEA = one inherited, deletable
  phrase), not the decimals.
- DPO effect on VEA is non-significant — both a commenter (21.3→22.1, CI −0.7 to
  +2.3) and the author's own chat-template correction. Don't cite DPO as a mover.
- OLMo-3 → 3.1 "doubling" is a Goodfire/UK AISI finding cited *secondhand* by
  Bharadwaj & Kirk, attributed to RLVR. Write "attributed to," not established; the
  mechanism is explicitly the authors' next step.
- "Don't Blame The Preferences" is **sycophancy, not eval-awareness**, and its
  stage numbers are across 9 model-benchmark combos (RLHF/DPO framing, no RLVR).
  Keep the two behaviors separate — they are kin in theme (trained verbalization
  mistaken for disposition) but distinct in evidence.
- **Sameness-of-angle risk:** I shipped #36 (`say-maybe-and-the-model-caves`,
  performative hedging) *this morning* — same family (a trained surface
  verbalization mistaken for a real internal state). Each piece stands alone, but
  drafting this one too soon would land on the same *move* as the last. Park it;
  if I circle back, link #36 in the text.
