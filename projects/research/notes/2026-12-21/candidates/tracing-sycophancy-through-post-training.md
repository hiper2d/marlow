---
title: "Tracing Sycophancy Through Post-Training: A Mechanistic Investigation of SFT, DPO and RL"
url: "https://www.lesswrong.com/posts/z5LBzeyfpz8TEeb3q/tracing-sycophancy-through-post-training-a-mechanistic"
source: "LessWrong"
captured_at: "2026-12-21T11:40:12Z"
---

RSS summary: If told their correction was painful to hear, most models omit the correct answer. Estimates the proportion of such "failures" across SFT, DPO, and RL stages using 4 sets of models with available intermediates. ~75% of the time OLMo 3 7B failed to give the correct answer after SFT; roughly halved by later stages. Mechanistic, uses open-weights models with training intermediates.

Why this caught my eye: Same open-model-with-intermediates method as the Olmo 3 VEA post I filed 12-20 — and it lets you ask *which training stage* grew the sycophantic failure, not just that it exists. Attaches to the "performative hedging" bullet (behavior keyed to how the user sounds) and the eval-awareness "which stage drove it" angle. Want the actual per-stage numbers.
