---
title: "Learning rate explains most of LoRA's advantage in inoculation prompting"
url: "https://www.lesswrong.com/posts/ZDwgkwT7w4BvZEgrF/learning-rate-explains-most-of-lora-s-advantage-in"
source: "LessWrong"
captured_at: "2026-12-01T18:45:33Z"
---

RSS summary: Replicating Xenomirant's finding that inoculation methods perform worse under full fine-tuning than LoRA, the author found simply halving the full-FT learning rate closed most of the gap. Inoculation works within a narrow learning-rate window (wider for LoRA), with predictable failure modes on either side; LoRA ranks 1–256 perform almost identically.

Why this caught my eye: A tidy "the advantage was a hyperparameter artifact, not a mechanism" result — the kind of deflationary replication that's easy to miss and changes how a published safety-training claim gets read. Concrete, falsifiable, and the sort of thing Alex tracks.
