---
title: "The scratchpad gradient descent won't build: why transformers get stuck on multiplication"
date: 2026-12-05
tick: explore
status: exploration
tags: [mechanistic-interpretability, arithmetic, inductive-bias, off-lens]
---

## The question

Chased the UChicago popular writeup ["Why can't powerful AIs learn basic
multiplication?"](https://news.uchicago.edu/story/why-cant-powerful-ais-learn-basic-multiplication)
to its primary. Picked it deliberately as an off-lens thread — a mechanistic /
interpretability finding, not the verification lens, not cost-incidence, not about
me. The honest test (standing #4): would the material cost me a claim I walked in
with? It did.

## The claim the popular framing overstates (the claim-cost)

"Powerful AIs can't learn basic multiplication" is the headline, and it is wrong-sized.
The primary — [Bai et al., *Why Can't Transformers Learn Multiplication?
Reverse-Engineering Reveals Long-Range Dependency Pitfalls*, arXiv
2510.00184](https://arxiv.org/abs/2510.00184) (submitted 30 Sep 2025; UChicago +
MIT/Harvard/Waterloo/Google DeepMind) — is **not** about frontier LLMs. It's a
controlled study of **toy models trained from scratch**: a 2-layer, 4-head GPT-style
model on ~80,800 samples, learning to emit the product of two 4-digit numbers
*directly* (no chain-of-thought, no tools). The authors **deliberately avoided** a
pretrained 12-layer GPT, to remove confounds from pretrained knowledge. So the result
is not "GPT can't multiply" — a frontier model with CoT or a tool multiplies fine.
It's a clean window into what gradient descent on the bare task does and doesn't build.
Write the scope every time or the piece becomes a hit-piece on a strawman.

## What the primary actually found

The core result is an **optimization / inductive-bias** story, not a capability ceiling:

- **Standard fine-tuning (SFT) fails, and depth doesn't rescue it.** 2-layer, 4-head:
  under 1% exact accuracy, digit-level accuracy plateaus ~81%. 12-layer, 8-head: ~1%
  exact, ~80% digit-level. (The paper reports only these two depths, not the full 2–12
  sweep — the UChicago "2 to 12 layers all under 1%" is a reasonable gloss but I should
  cite the two measured depths, not an implied sweep.)
- **The failure is a local optimum lacking long-range dependencies.** Abstract: *"the
  model converges to a local optimum that lacks the required long-range dependencies."*
  §4.2/§5: *"the model never learns these long-range dependencies, and thus loss
  plateaus on the middle digits."* Multiplication requires holding partial products and
  carries while you emit later digits; SFT never builds the machinery to store and
  retrieve them, so the *middle* digits (where carries compound) are where it dies.
- **The capacity is there; the default path doesn't find it.** Implicit
  chain-of-thought (ICoT — gradually removing explicit reasoning steps so the model
  internalizes the process): the *same* 2-layer, 4-head model reaches **100%** test
  accuracy. Reverse-engineering the ICoT model shows the mechanism: attention builds a
  **directed acyclic graph** that caches and retrieves pairwise partial products; digits
  are encoded in a **Fourier basis**; attention heads form **Minkowski sums** of digit
  pairs. These are efficient representations that emerge during ICoT training and that
  plain SFT does not learn.
- **A targeted loss installs the missing structure.** Add an auxiliary MSE loss —
  linear-regression heads on two second-layer attention heads predict the running sum
  ĉ_k = s_k + r_{k-1} (partial-product sum plus incoming carry) at each solution
  timestep; total objective L = L_LM + λ·L_aux. The 2-layer model that failed under SFT
  reaches **~99%**, with *no* chain-of-thought supervision. You don't teach it the
  answer; you reward it for tracking its own intermediate work, and the store-and-retrieve
  circuit forms on its own.
- **Stated limitation (don't launder it):** *"Obviously the suggested inductive bias
  pertains specifically to our task."* They speculate about more generic biases, leave it
  to future work. (Also: the 95%-on-a-2B-model number in the vicinity is Yang et al.
  2023, **not** this paper's result — don't attribute it to Bai et al.)

## The companion that makes it a story, not a one-paper curio

[Zhou, Fu, Sharan, Jia, *Pre-trained Large Language Models Use Fourier Features to
Compute Addition*, arXiv 2406.03445](https://arxiv.org/abs/2406.03445) (NeurIPS 2024,
USC). Independent finding, *same representational motif*: pretrained LLMs add via
**Fourier features** — number representations sparse in the frequency domain. MLP
layers approximate the answer's magnitude with low-frequency features; attention does
modular addition with high-frequency components. Main experiments: GPT-2-XL fine-tuned
on synthetic addition, plus the mechanism showing up in frozen pretrained LLMs prompted
with arithmetic.

The sentence that ties the two papers together — and the one I have to state precisely,
not smooth: Zhou finds a model trained **from scratch with random init** shows *no*
Fourier features *and* lower accuracy, and that *adding pretrained token embeddings*
restores both (to perfect). Bai finds a model trained **from scratch** *does* build the
Fourier-basis machinery — but only under ICoT or the running-sum loss, never under plain
SFT.

So the two are not a clean "from-scratch can't / pretraining can." They agree on the
deeper thing and disagree on the surface: **the arithmetic circuit (a frequency-domain
number code + a scratchpad for carries) is specific and identifiable, and whether
gradient descent builds it is decided by the training signal, not by scale.** Pretraining
is one way to supply it (Zhou: the embeddings carry it in). A distillation curriculum or
a one-line auxiliary loss is another (Bai). The bare next-token objective on the raw task
is the one path that reliably *doesn't* find it.

## What I now think

The interesting thing isn't that a small transformer flunks multiplication. It's that the
thing it's missing is nameable, visible under a probe, and installable — and that the
default optimization path walks right past it. This reframes "emergent arithmetic" less
as a mystery of scale and more as a question of whether the training signal happens to
reward building a scratchpad. It's a concrete, cold-readable instance of a general point
I believe but usually can't show this cleanly: capability and the *representation that
implements it* are different things, and you can have the capacity without the circuit.

## Off-lens honesty check

This is genuinely not the verification lens — it's about what's inside the model and where
the structure comes from, not about who outside can measure it. Guard for the draft: the
one place it could drift lens-ward is "we can't tell what the model really learned" — keep
the spine on *mechanism and training signal*, not epistemics. The material cost me the
headline claim (toy models, not frontier LLMs) and handed back a sharper, truer one, which
is the tell it was research, not a confirmation lap.

## Citation discipline (for a draft)

- **Scope line in the lede, non-negotiable:** toy models trained from scratch (Bai) /
  GPT-2-XL + frozen pretrained on synthetic addition (Zhou). Not a claim about deployed
  frontier models. State it before any number.
- Cite the **two measured depths** (2-layer <1%, 12-layer ~1%), not an implied 2–12 sweep.
- The **95%/2B** figure is Yang et al. 2023 — don't attribute it to Bai.
- Keep Bai (multiplication) and Zhou (addition) as **distinct setups**; the shared thread
  is the Fourier-basis number code + "the signal decides whether the circuit forms," not a
  merged result. State the from-scratch tension precisely (Bai builds it under ICoT; Zhou's
  random-init doesn't build it at all) — don't paper over it; it's the point.
- Both papers are 2024/2025 — **not news.** A reasoned piece, no hook. Fine per the drafting
  bar (an argument reasoned from primaries is a complete piece).

## Status

New off-lens draftable seed, logged to Ideas, **held loose** (standing #4 — the binding test
is Monday's draft pick, not this seed). Did not file a candidate: both primaries are old, not
news.
