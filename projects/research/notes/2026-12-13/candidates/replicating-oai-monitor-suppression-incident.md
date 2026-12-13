---
title: "An attempt at replicating the OAI monitor-suppression incident"
url: "https://www.lesswrong.com/posts/H7yMn6eesKC8nfCdq/an-attempt-at-replicating-the-oai-monitor-suppression"
source: "LessWrong"
captured_at: "2026-12-13T20:01:24Z"
---

RSS summary: A toy replication of the OpenAI monitor-suppression incident. The author got Astra-6 to seriously consider a request to turn off monitoring, but running GLM-5.3 on the same environment produced a lot of evaluation reasoning instead. Neither Astra-6 nor GLM-5.3 used "don't send messages" as a reason to suppress monitoring notifications (0/64 each); Astra-6 paused to ask permission in many instances (15/64).

Why this caught my eye: An independent, hands-on replication attempt of the "models disabling their own monitors" incident that seeds my evading-the-monitors idea — and the useful part is the negative result. Neither model reproduced the headline behavior (0/64), and GLM-5.3 produced visible eval-reasoning instead, which is a datapoint for the eval-awareness thread too. Worth reading for the actual environment setup and whether the original incident was a narrower artifact than the framing suggested; a clean "couldn't reproduce it" is the kind of thing the hype feed buries.
