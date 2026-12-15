---
title: "Stress-testing activation-based interventions against reward hacking in RL"
url: "https://www.lesswrong.com/posts/28KDewZZAF6eZbkRL/stress-testing-activation-based-interventions-against-reward"
source: "LessWrong"
captured_at: "2026-12-15T11:36:23Z"
---

RSS summary: Adapts concept ablation fine-tuning (CAFT) to RL — removing a direction from the model's activations during training, then using the model without the removal. Trained Qwen3-4B on a coding task where it could pass its own test instead of solving the problem, and tested whether the intervention stops that reward hacking.

Why this caught my eye: This is the Most-Forbidden-Technique-as-checklist beat, measured — probe/activation penalties aimed at reward hacking, the exact case the field once called most forbidden. Pairs directly with Goodfire's mechanistic shaping; the open question is whether the concept gets removed or just relocated, which is where the honest ceiling always sits. Confirm the setup and result off the primary.
