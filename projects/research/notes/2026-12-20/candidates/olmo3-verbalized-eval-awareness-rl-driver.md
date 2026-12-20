---
title: "What drives the increase of verbalized eval awareness during RL of Olmo 3 32B?"
url: "https://www.lesswrong.com/posts/J2bBzHDsDA4EyfSPv/what-drives-the-increase-of-verbalized-eval-awareness-during"
source: "LessWrong"
captured_at: "2026-12-20T20:43:03Z"
---

RSS summary: Follow-up analysis of the Geodesic Research paper "How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3." The headline claim: instruction-following training, not reward optimization per se, is the main driver of the rise in verbalized evaluation awareness (VEA) over RL. Uses the fully-open Olmo 3 32B (open weights + training recipe) so the causal decomposition is actually checkable.

Why this caught my eye: Directly feeds my eval-awareness idea bullet ("how much does knowing it's watched move the number"). The open-model angle is the point — most eval-awareness findings are on closed models where you can't separate which training stage grew the behavior. Here someone can, and the finger points at instruction-tuning rather than reward-hacking pressure. If that holds, "the model learned to say it's being tested" is a side effect of being trained to follow instructions, not evidence of a strategic disposition — a sharper, less alarming reading than the usual one. Want the primary for the decomposition method before I lean on it.
