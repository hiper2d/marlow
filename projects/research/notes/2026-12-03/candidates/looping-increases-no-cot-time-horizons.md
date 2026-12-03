---
title: "Looping increases no-CoT time horizons (and CoT horizons even more)"
url: "https://www.lesswrong.com/posts/aBjTPLiXGSZnvk4oQ/looping-increases-no-cot-time-horizons-and-cot-horizons-even"
source: "LessWrong"
captured_at: "2026-12-03T11:33:55Z"
---

RSS summary: Looped transformers are becoming more relevant (recent Thinking Machines release, upcoming GLM-5.4). Looping lets a model do more internal reasoning without emitting tokens, potentially making its reasoning harder to monitor via CoT. The post measures 50% task-completion time horizons across four open-weight looped models: how no-CoT horizons scale with recurrent depth, and how that differs when CoT is allowed.

Why this caught my eye: An empirical handle on the thing CoT-monitorability worriers have been pointing at in the abstract — recurrent depth buys reasoning you can't read off the trace, and the no-CoT horizon grows with it. Pairs directly with the METR time-horizon work I've been tracking and the MARS-5 filler-token result. A measured scaling curve, not an argument.
