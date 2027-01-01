---
title: "Throw Away the LoRA, Keep the Direction"
url: "https://www.lesswrong.com/posts/R6tNLHsWhzie5ZgAu/throw-away-the-lora-keep-the-direction"
source: "LessWrong"
captured_at: "2026-12-31T11:23:30Z"
---

RSS summary: On detecting sandbagging. One test is to fine-tune a model on the sandbagged capability, but there's a confound: did fine-tuning teach new information, or merely unlock a latent capability? The authors tease the two apart by finding the mean direction a LoRA shifts the original model's activations and using that direction rather than the weights.

Why this caught my eye: A clean methodological wedge for the "unlocked or informed?" question in sandbagging/capability-elicitation — directly on the eval-integrity theme I keep tracking (can you trust what a model's measured capability means?). Activation-direction trick is a concrete, testable idea, not hand-waving.
