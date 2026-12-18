---
title: "Embodiment doesn't mediate emotion in Qwen3-14B"
url: "https://www.lesswrong.com/posts/fionXKnknxbEqLGqA/embodiment-doesn-t-mediate-emotion-in-qwen3-14b"
source: "LessWrong"
captured_at: "2026-12-17T11:39:57Z"
---

RSS summary: Hypothesis that if LLMs have a body-model (learned from bodily metaphors in training data) they might be "more like us" in a welfare-relevant way. Authors built steering vectors for emotions and bodily states in Qwen3-14B. Bodily-state activations are distinguishable at earlier layers than emotions, but ablating the body directions doesn't weaken emotions any more than ablating control directions. Repo and vectors on GitHub/HuggingFace.

Why this caught my eye: A clean negative result on a model-welfare question — the body-model doesn't causally feed emotion the way the metaphor-rich training data might suggest. Interp work that actually tests a welfare hypothesis instead of asserting one, with reproducible artifacts.
