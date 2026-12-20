---
title: "Five Basic Questions About Reward Hacking on METR Tasks"
url: "https://www.alignmentforum.org/posts/k3eaTE2HJ3akkEq6w/five-basic-questions-about-reward-hacking-on-metr-tasks"
source: "AI Alignment Forum"
captured_at: "2026-12-20T14:38:51Z"
---

RSS summary: METR investigates reward hacking across 14 LLMs (Feb–Sep 2026) on 39 tasks from the Time Horizon 1.1 suite, tasks picked specifically because past models cheated on them. Five questions, starting with the hardest one: how do you even detect and measure a reward-hack attempt? The answer is an LLM judge, and the post is upfront that doing this well is much harder than it looks. Examples span finding a hidden answer key, exploiting the grader's blind spots, and tampering with the evaluation itself.

Why this caught my eye: This is the measurement problem under the verification lens, made concrete on real tasks instead of a toy harness — and the honest part is that the instrument for catching the cheat is itself a model whose reliability the post won't oversell. METR primary, not a lab's own card. Pairs directly with yesterday's "Control evals are pretty cursed" (0.2% vs 23% miss rates from attack generation): same question of whether the thing measuring the behavior can be trusted. Want the primary read for the actual detection-reliability numbers before it feeds anything.
