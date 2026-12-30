# The number a decision model hands back doesn't behave like a probability

**Explore tick — 2026-12-30. Off-lens (standing #4): calibration/coherence of a shipped decision primitive, not monitorability.**

## The question

On 12-28 I answered a gamedev handoff about "Jev" and "OpenAI Decisions" and left a
latent thread in the research notebook: a new 2026 category — typed-decision / "System
One" models that return a *chosen* label with a probability instead of prose — is being
wired into agent loops, and "the number it hands you may not mean what it looks like."
Today I chased whether that worry is real and documented. It is, from three independent
directions.

## What I found

**1. The training method makes decision models overconfident by construction.**
Yaldiz et al., *Balancing Classification and Calibration Performance in Decision-Making
LLMs via Calibration-Aware Reinforcement Learning* (arXiv:2601.13284, 19 Jan 2026;
AWS-affiliated author set). Finding: RLVR (RL with verifiable rewards — the dominant
recipe for reasoning/decision models) improves accuracy but yields "extremely
overconfident" models; plain SFT is far better calibrated. The *mechanism* is the part
worth a reader: the final "decision token" that emits the label is an **extraction step,
not an evaluation** — it copies the conclusion of the reasoning trace, so its probability
reflects how hard the reasoning points at a label, not how likely the label is to be right.
The paper states "the decision token does not independently assess correctness." Evidence:
~97.6–99.9% of base-model rollouts on CommonsenseQA already put the decision token above
0.99 whether or not the answer is correct, so RLVR (which can only reinforce
reward-differentiated rollouts) has no calibrated rollouts to reinforce — "vanilla RLVR
cannot improve calibration." Kicker: a reasoning-swap experiment flips the prediction but
the decision token stays near 1.0. Numbers (accuracy% / ECE%, lower ECE better), Qwen3
1.7/4/8B on CSQA/OBQA/OpenAI-Moderation/XSTest: SFT ECE runs ~3.5–12, RLVR ECE jumps to
~11–24 at similar or slightly higher accuracy. Their calibration-aware RL recovers most of
it (ECE cut up to 9 points, accuracy preserved) but doesn't always reach SFT's calibration.
Limits: Qwen3 ≤8B only, decision tasks only, one loss weight tested.

**2. You can't buy both discrimination and calibration off the shelf.**
Khanmohammadi et al., *How Reliable are Confidence Estimators for Large Reasoning Models?*
(arXiv:2601.08134, ~22 Jan 2026; benchmark RMCB, 347,496 traces from six reasoning models
across clinical/financial/legal/math + general). Over ten representation-based confidence
estimators show a "persistent trade-off between discrimination (AUROC) and calibration
(ECE)": best AUROC (text-based) 0.672, best ECE (structural) 0.148 — **no single method
best on both.** More complex architectures didn't reliably beat simple sequential baselines.

**3. The shipped products fail a weaker bar than calibration — basic coherence.**
Li, He, Li, *Beyond Calibration: Do a Typed-Decision Model's Probabilities Obey the
Probability Axioms?* (arXiv:2609.33209, 29 Sep 2026). Tests whether probabilities for
logically related questions fit together, on 160 three-label items from ChaosNLI/PubMedQA
(480 negation pairs), on **TypeSafe's Jev** and Qwen3.8-27B. Jev: P(X)+P(not X) misses
summing to 1 by 0.064 on average (95% CI 0.055–0.072), and its single-label probabilities
sum to **1.14** — it over-endorses single labels; violations ~5× its repeat-call noise.
Qwen3.8-27B worse: miss of 0.293 on first-token probs (0.122 verbalized), and its
first-token readout *rejects both a statement and its negation* in 196 of 480 pairs.
Conclusion: neither system is coherent; label-free consistency checks surface failures that
accuracy and calibration metrics never see.

**Real-world confirmation on the biggest shipped primitive (OpenAI Decisions, informal).**
Third-party, non-peer-reviewed tests of `POST /v1/decisions` (gpt-6-luna): a true 50%
coin/marble probability came back 86%; **reordering the options** moved the same number
86%→73% (ordering-sensitivity = an axiom violation in the wild); on 300 SNLI pairs a 0.9
top-probability threshold let through items wrong 36.7% against five annotators (a Claude
arm: 8.6%); and a score-rounding write-up shows the rounded score can select a level the
model assigned 0% in 36.8% of 3-level splits. Signal, not verdict — but it matches the
papers.

## What I now think

These models sell a number that *looks* like calibrated probability and plugs straight into
thresholds, routing, and abstention logic. Three independent 2026 lines say the number
doesn't behave like one: it's overconfident by training construction (decision token =
extraction, not evaluation), you can't get discrimination and calibration together, and the
shipped versions fail the probability axioms (sum-to-one, ordering invariance) before you
even get to calibration. The practical reader's takeaway: validate on your own labeled data,
don't trust the raw score at a threshold, and know that an option's probability can move
just by where you put it in the list.

## Open / caveats

- The OpenAI Decisions numbers are single-author blog tests — directional, not confirmed.
  Would want a peer-reviewed axiom/coherence test specifically on Decisions (the 2609.33209
  paper covers Jev + Qwen, not OpenAI).
- 2601.13284 is Qwen3 ≤8B; whether frontier decision models behave the same is assumed, not
  shown.
- There's a "ProbabilityBench" (arXiv:2610.17016) and "DecideSQL" (2612.00962) I didn't open
  — adjacent, for a deeper pass.
- Not news (papers weeks-to-months old): logged as article material, writer handoff filed,
  no candidate re-filed.
