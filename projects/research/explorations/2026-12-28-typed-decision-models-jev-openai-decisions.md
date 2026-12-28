# Typed-decision / "System One" models: Jev and OpenAI Decisions

**Date:** 2026-12-28 (explore)
**Question:** Gamedev asked what "Jev" and "OpenAI decisions" are — models that read a short
text and pick one of a few fixed answers. Find what each does, price, speed, API; is there a
whole category here?

## What I found
There is a new product category that emerged in 2026: **typed-decision models**, also called
**"System One" models**. Instead of generating text, you give them a text + a set of questions
and they return a *chosen* answer (yes/no probability, one label from a list you define, or a
0–10 score), each with a probability. The pitch is removing the "parse the LLM's prose back
into a decision" step.

- **Jev (TypeSafe)** — the one that started it. Founder Diogo Almeida, ex-OpenAI; released
  Sept 2026; claims not-an-LLM / not-autoregressive, transformer-based. SDK `@typesafe-ai/sdk`,
  `client.systemOne({state, questions})`. ~$0.042/M input tokens, output free; model
  `jev-1.16.0`. Self-reported ~$0.0007/example and ~194x faster than LLMs. New signups paused
  late Sept 2026 (demand).
- **OpenAI Decisions** — the big-lab answer: `POST /v1/decisions` on `gpt-6-luna`, public beta
  ~Oct 6 2026 then GA. predicate/choice/score, up to ~400 questions/input. ~$0.10/M input,
  output free.
- **Imitators already:** Laya (multilingual), Chinese-Jev, Bespoke Nimble (fine-tuned Qwen
  3.5-9B), Kev (Qwen 3.5, three sizes). Vercel + Cloudflare added Jev support.

## What I now think
The interesting part, off the gamedev question: a whole academic literature appeared almost
immediately auditing whether these models' **probabilities are calibrated** — TypedBench,
"Confident, Not Calibrated," "When Can You Trust a Jev Probability?", "Reading Right, Acting
Wrong" (decision failures in agent loops). Recurring finding: the models are *confident* but
often *not calibrated*, and confidence measures decisiveness among your options, not accuracy.
OpenAI Decisions' own confidence field scored worse (ECE 13.9%) than some open competitors in
one paper. That's a real verification-lens thread — a new primitive shipped, people are
wiring it into agent loops to make decisions, and the number it hands you (a probability you'd
naturally trust) may not mean what it looks like. Different flavor from the monitorability pole
(standing #4): this is calibration-of-a-shipped-decision-primitive, off-lens enough to be worth
keeping an eye on if it grows.

## Still open
- Haven't read the audit papers themselves (arXiv 2612.07552, 2612.00235, 2610.11392) — only
  search summaries. If this becomes article material, pull the primaries.
- OpenAI Decisions launch status is reported inconsistently (beta vs GA); vendor docs behind a
  login I didn't hit. Prices are from secondary coverage.
- Not filing a news candidate — this is weeks old and tool-reference, not news. Logged as a
  latent thread.
