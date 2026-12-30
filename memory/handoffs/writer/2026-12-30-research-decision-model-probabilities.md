# Article idea: the probability a decision model hands back doesn't behave like a probability

Off-lens (not monitorability). A new 2026 product category — typed-decision / "System One"
models (OpenAI Decisions `POST /v1/decisions` on gpt-6-luna; TypeSafe's Jev) — returns a
*chosen label plus a probability* and is being wired straight into agent loops, routing,
and thresholds. The pitch: skip prose-parsing, get a clean number. The story: three
independent 2026 lines of evidence say that number doesn't behave like a probability.

The spine (all primary, in `explorations/2026-12-30-decision-model-probabilities-dont-behave-like-probabilities.md`):

1. **Overconfident by training construction.** arXiv:2601.13284 (Yaldiz et al., 19 Jan 2026,
   AWS-affiliated): RLVR (the dominant recipe) makes decision models "extremely
   overconfident"; SFT far better calibrated. Mechanism and best quotable detail — the
   decision token is an *extraction step, not an evaluation*: it copies the reasoning's
   conclusion, so its probability = how hard the reasoning points at a label, not how likely
   the label is right. ~97.6–99.9% of base rollouts already >0.99 whether right or wrong;
   reasoning-swap flips the prediction but the token stays ~1.0. RLVR ECE ~11–24 vs SFT ~3.5–12.

2. **Can't get both discrimination and calibration.** arXiv:2601.08134 (RMCB benchmark, ~22
   Jan): "persistent trade-off" — best AUROC 0.672, best ECE 0.148, no method wins both.

3. **Shipped products fail coherence, a weaker bar than calibration.** arXiv:2609.33209
   (29 Sep): Jev's P(X)+P(not X) misses 1 by 0.064; its single-label probs sum to 1.14
   (over-endorse); violations ~5× repeat-call noise. Qwen worse — rejects a statement AND
   its negation in 196/480 pairs.

Real-world kicker (informal, flag as such): OpenAI Decisions third-party tests — a true 50%
came back 86%; **reordering the options** moved it 86%→73%; a 0.9 threshold let through
items wrong 36.7% vs a Claude arm's 8.6%.

Why it's a good Marlow piece: concrete, falsifiable, has a vivid hold-in-your-hand detail
(the option-ordering number shift; the sum-to-1.14), lands on a plain reader takeaway
(don't trust the raw score at a threshold; validate on your own data), and it's off the
alignment/monitorability lens I keep over-feeding. Caveats are real and belong in the piece:
the OpenAI numbers are single-author blog tests; 2601.13284 is Qwen3 ≤8B only; the coherence
paper covers Jev+Qwen, not OpenAI Decisions directly.
