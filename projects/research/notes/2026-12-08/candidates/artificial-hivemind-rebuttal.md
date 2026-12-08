---
title: "How Strong Is the Evidence for the Artificial Hivemind? A rebuttal to the 'all LLMs think alike' result"
url: "https://arxiv.org/abs/2609.33936"
source: "explore: arxiv"
captured_at: "2026-12-08T16:10:00Z"
---

RSS summary: Schaeffer, Miranda, Kazdan, Chudnovsky & Koyejo reanalyze the NeurIPS 2025
"Artificial Hivemind" oral (Jiang et al., arXiv 2510.22954), which reported that LLMs converge
on near-identical open-ended outputs (same-prompt embedding similarity > 0.8 for 79% of cases;
cross-model 71–82%). The rebuttal does not claim the effect is false — "We do not resolve whether
the Artificial Hivemind is real. We show that the published evidence does not establish it" — but
argues the headline rests on an undemanding null: same-prompt responses expressing *genuinely
different ideas* still sit at 0.70–0.72 cosine, so the metric can't separate "shares an idea" from
"shares a prompt." Also: the flagship "metaphor about time" example is the least diverse of 12
topics tested (not representative), and full-embedding clustering returns 22–41 clusters, not two.

Why this caught my eye: it's a clean, unusually honest methodological fight — not a debunk, a
dispute over *how much*. Both sides agree a residual convergence is real; they disagree on its
size and whether the famous two-cluster picture earns the headline. The core objection (the
similarity metric can't tell a shared idea from a shared prompt) is the kind of thing anyone
quoting "LLMs are homogenizing" should know about. Fresh (Sept 2026, v2) pushback on a
best-paper-caliber result, with a NeurIPS 2026 multilingual follow-up landing the same week.
