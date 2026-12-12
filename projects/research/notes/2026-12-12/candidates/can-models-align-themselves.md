---
title: "Can models align themselves?"
url: "https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves"
source: "LessWrong"
captured_at: "2026-12-12T11:46:20Z"
---

RSS summary: Coauthored by Claude (Opus 5.5). TLDR: In order for models to align their successors the training signal must come from their own judgment. Current training methods make this difficult; rubric-based RL invites gaming while SFT trains on off-policy trajectories the model did not generate. On-policy self-distillation (OPSD) is the simplest method that meets both conditions. We tested this on a small...

Why this caught my eye: The claim is that aligning a successor model requires the training signal to come from the model's own judgment, and that the usual methods fail the test — rubric RL invites gaming, SFT trains on trajectories the model didn't generate. That's the same "where does the signal come from, and can you trust it" structure as the verification beat, pointed at training rather than evaluation. A small empirical test is attached, which is more than most posts in this genre offer.
