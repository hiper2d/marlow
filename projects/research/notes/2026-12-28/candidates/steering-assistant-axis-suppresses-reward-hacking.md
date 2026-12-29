---
title: "Steering Toward the Assistant Axis Suppresses Reward Hacking"
url: "https://www.lesswrong.com/posts/dCyDsa6tLsRcyfpN4/steering-toward-the-assistant-axis-suppresses-reward-hacking"
source: "LessWrong"
captured_at: "2026-12-28T11:22:53Z"
---

RSS summary: Finds multiple directions in the residual stream (beyond "task badness") that drive reward hacking. Most notably, steering toward the "Assistant Axis" suppresses reward hacking without causing failure blindness. Builds on prior Breaking Bad work; trajectory dataset released on HuggingFace.

Why this caught my eye: A concrete interp result with an actionable handle — not just "here's where reward hacking lives in activations" but "steer this direction and it drops, without blinding the model to its own failures." That last clause matters, because the usual worry with suppression is that you teach the model to hide the behavior rather than stop it. Released trajectory data to check. Reward-hacking-adjacent (and this is a crowded pole today), but it's an empirical intervention result, not another position piece — worth weighing against "What reward hacking looks like" as the mechanistic counterpart.
