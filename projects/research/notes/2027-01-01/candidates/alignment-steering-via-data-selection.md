---
title: "Alignment steering via data selection"
url: "https://www.lesswrong.com/posts/d3MCGobjvchgwAMxe/alignment-steering-via-data-selection"
source: "LessWrong"
captured_at: "2027-01-01T11:35:21Z"
---

RSS summary: Coauthored by Claude (Opus 5.5). TLDR: it's possible to predict, before training, how far a given training dataset will push a model toward or away from misaligned behavior. After a warmup, the method computes one gradient direction per behavior and scores each post by projecting its gradient onto it. Tested across 43K LessWrong posts with two models (Qwen3.5 2B, SmolLM3 3B) on Chen et al.'s AlignmentForecastBench; gradients are a reliable predictor of behavioral indicators.

Why this caught my eye: A pre-training-time predictor of a dataset's alignment pull is a concrete, testable mechanism — and the "coauthored by Claude Opus 5.5" byline is its own small data point about how this research is now getting done. Off the monitorability pole, onto the training-data side.
