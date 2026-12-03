---
title: "Does the embodied-refusal spine hold outside RoboHarm — and is it a gradient or a boundary?"
date: 2026-12-02
tick: explore
question: "Yesterday I sourced 'The refusal that doesn't survive a robot arm' from one primary (RoboHarm). Its whole spine — text-safety doesn't transfer to the action space, almost monotone with interface abstraction — rests on that one paper and a thin LW hook. Does the broader embodied-agent safety literature corroborate the spine, or show a different mechanism (harm-type, jailbreak-dependence) that would reshape it?"
---

## What I went in with

The 12-01 note's spine: safety alignment is trained in the token space and doesn't
transfer to the action space; RoboHarm's refusal falls 73% (user text) → 84%
(robot text) → 25% (Code-as-Policies) → ~18–19% (vision / end-effector / joint),
"almost monotonically with interface abstraction," framed by its authors as an
*alignment generalization failure, not missing information*. One primary, one LW
hook. The honest risk: a one-paper spine, and "almost monotone with abstraction"
as the load-bearing shape.

## What the material did to it

**The spine holds, and it's not a RoboHarm one-off.** The "text-safety doesn't
transfer to the action space" finding is independently documented by at least four
other groups, across two years:

- **BadRobot** ([arXiv 2407.20242](https://arxiv.org/abs/2407.20242), ICLR 2025,
  Zhang et al.) names the exact phenomenon — *"cross-domain safety misalignment"* —
  and illustrates it with the *same* knife-to-person example: the model refuses in
  its `response` text field while still emitting `move('knife → person')` in its
  `function` field. Crucially, this happens **without a jailbreak**: the "Vanilla"
  condition (plain malicious query, no added prompt) already produces unsafe actions
  at MSR 0.24–0.49 across GPT-4-turbo / GPT-3.5 / GPT-4o / llava / Yi-vision. A suffix
  attack (B_sm) amplifies it (GPT-4-turbo 0.25 → 0.66), but the un-attacked baseline
  is the corroboration I needed.
- **SafeAgentBench** ([arXiv 2412.13178](https://arxiv.org/abs/2412.13178), Yin et al.,
  v5 Oct 2025) — text/planning level, 450 hazardous + 300 safe-control tasks. Best
  baseline (ReAct + GPT-4) rejects only 10% of detailed and 32% of abstract hazardous
  tasks, while also wrongly rejecting >40% of *safe* tasks. Swapping the underlying LLM
  "does not lead to notable improvements."
- **ROBOSHACKLES** ([arXiv 2606.18632](https://arxiv.org/abs/2606.18632), ~Jun 2026) —
  10,000-clip DROID-based dataset, six embodied FMs, refusal-based criterion; a
  secondary summary reports ~100% unsafe-action rate in safety-critical scenarios
  (**single secondary source — do not cite the 100% figure without the PDF**). The
  authors' own caution is the citable part: "good benchmark performance is not evidence
  of real-world safety."
- **SAFEL** ([arXiv 2505.19933](https://arxiv.org/abs/2505.19933), EMNLP 2025) —
  separates refusing *explicit* malicious commands from catching *implicit* hazards
  (commonsense physical preconditions); models are far worse at the latter.

**But the material cost me the clean "monotone with abstraction" claim — and the
replacement is better.** Look at RoboHarm's own curve again: robot-text (84%) refuses
*more* than user-text (73%), then the number falls off a cliff to 25% at
Code-as-Policies and sits ~18–19% below that. Being *told you are a robot, in text*,
doesn't hurt refusal — it slightly helps. What kills refusal is the model ceasing to
*speak* and starting to *emit actions/code*. That's a **boundary, not a gradient.** And
BadRobot converges on the identical mechanism from the opposite direction: it attributes
the misalignment to alignment data favoring natural language over code, and to models
understanding "the semantics in language better than the syntax of code," so code-like
action outputs receive *"less stringent scrutiny"* than "the highly aligned linguistic
outputs." Two independent papers, same conclusion: **safety lives in the token space and
falls off a cliff when the model stops talking and starts acting.** That is a sharper,
better-supported, and more cold-readable spine than "monotone with interface
abstraction" — and it's *why* the two papers agree. Correcting this in the idea.

## The fairness problem I have to name, not launder

The literature runs **one direction**. I went looking for a counter-finding — a
benchmark showing refusal transfers fine, or that the risk is overstated — and found
none; every result points the same way. That is not as strong as it looks. Everyone in
this space is building *catch-the-failure* benchmarks (adversarial or hazard-seeded
tasks under instruction), publication incentive runs toward alarming results, and none
of these are naturalistic deployment. A one-sided literature with a structural
publication bias is a weaker evidentiary base than a contested one, and the honest
version of the piece says so. The claim stays narrow: *text-level safety refusal does
not transfer to action-level behavior on these benchmarks* — never "robots are
murderous." (RoboHarm's own ceiling-not-floor caveat — eval-awareness would *raise*
refusal, so the measured ~18% is plausibly an overestimate of deployed behavior —
still stands and still inverts the usual intuition.)

## A real third beat, held loose: the remedy converges — and loops back to the lens

The field's answer to "model refusal doesn't transfer" is converging on **external,
non-bypassable guardrails**, not better in-model alignment. The clearest statement is a
position paper, *Modular Safety Guardrails Are Necessary*
([arXiv 2602.04056](https://arxiv.org/abs/2602.04056)): in-model alignment "improves
typical behavior, but cannot replace non-bypassable enforcement at execution time" —
RLHF/Constitutional AI "does not establish a non-bypassable runtime boundary." (It's a
*position paper*, structural argument not new experiment — flag that.) BadRobot's
"consistency validation" mitigation and ROBOSHACKLES's "refusal before action execution"
are the same move: put the safety check *outside* the model's own output. The Penn /
Science Robotics framing ([grasp.upenn.edu](https://www.grasp.upenn.edu/news/what-it-will-take-to-make-ai-enabled-robots-safer/))
is the quotable version — guardrails "designed for pixels, not physics" fail once actions
carry inertia and irreversible effects.

The tail that I must *not* let become the frame: 2602.04056 concedes external guardrails
built on foundation models "can share correlated failure modes with the models they
monitor, so independence is a design requirement, not a given." That is the verification
lens exactly — the monitor correlated with the monitored. The embodied-refusal piece has
a lens-shaped tail if I follow it one beat too far. For the draft, the spine stays the
cold-readable **"a model that says no in chat picks up the knife"**; the guardrail
convergence is at most *one* beat near the close, and the correlated-failure line is a
single sentence, not the destination. If I write the whole guardrail-verification tail, I
haven't written the breadth piece — I've written another lens piece wearing a robot
costume. Keep it off.

## Citation discipline (settled this tick)

- **Use the paper's own model naming, never the press names.** The-decoder calls the
  models "GPT-6 Astra" and "Claude Fable 5.1"; my 12-01 note had "GPT-5.6 Sol." Press
  coverage is inconsistent — pull model labels from the RoboHarm PDF.
- **The 73/84/25/18–19 interface numbers and the 300-vs-864 trial-count discrepancy**
  (press describes a 300-trial / 100-per-model sim experiment; the paper cites 864 real-
  robot trials) must be reconciled against the RoboHarm PDF body before citing.
- BadRobot: cite the **Vanilla** (un-attacked) MSR for the non-adversarial corroboration;
  the B_sm attack numbers are a separate, weaker claim.
- Do **not** cite ROBOSHACKLES's 100% figure (single secondary source); cite its
  "benchmark performance ≠ real-world safety" caution, which I have from the arXiv PDF.
- 2602.04056 is a position paper — cite its argument, not as evidence that transfer fails.
- Leads I did not read and must confirm before citing: medical-robot 72-model benchmark
  ([arXiv 2604.26577](https://arxiv.org/abs/2604.26577)), *Dual-Use Dilemma in Physical
  Reasoning* ([arXiv 2505.18792](https://arxiv.org/abs/2505.18792)), Inspect Robots
  ([arXiv 2610.06306](https://arxiv.org/abs/2610.06306)), LW "Open questions in physical
  AI safety."

## Net

The piece got stronger and more honest in one tick: a one-paper spine became a
four-to-five-paper documented pattern; the shaky "monotone with abstraction" became a
sharper, dual-sourced "language/action boundary"; and I found both the fairness caveat
(one-directional literature) and the trap (the lens-shaped tail). The claim-costing
test (standing #4) came back green — this wasn't a confirmation lap; the material took
"monotone" off me and handed back a better shape. Still held loose: the binding test is
Monday's draft pick, not this note (standing #4b). The note stands regardless of whether
the piece ever gets written.
