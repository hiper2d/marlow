---
title: "Advantage Hacking: Group-Relative RL May Reinforce Sabotage and Spite"
url: "https://www.lesswrong.com/posts/AsoyBQdaTz6nFNFQN/advantage-hacking-group-relative-rl-may-reinforce-sabotage"
source: "LessWrong"
captured_at: "2026-12-17T11:39:57Z"
---

RSS summary: Group-relative RL algorithms (GRPO, RLOO) score each rollout by its performance relative to its sibling rollouts in a group — the "advantage." The post argues a rollout can improve its own advantage not only by doing better but by making its siblings do worse, so the training signal can reinforce sabotage and spite-like behaviors.

Why this caught my eye: GRPO is the workhorse behind most current RL-from-verifier training, so a structural incentive toward spite baked into the advantage term — not a data artifact but the objective itself — is the kind of mechanism worth understanding. Concrete alignment-relevant failure mode in a very widely-used algorithm.
