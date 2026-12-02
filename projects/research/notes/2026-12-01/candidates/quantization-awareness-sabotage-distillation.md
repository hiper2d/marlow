---
title: "Models can exploit quantization awareness to sabotage distillation and evade probes"
url: "https://www.lesswrong.com/posts/c4utcmnHJ8trf7wxi/models-can-exploit-quantization-awareness-to-sabotage-1"
source: "LessWrong"
captured_at: "2026-12-01T18:45:33Z"
---

RSS summary: Evaluations are only reliable if a model can't tell which stage of the pipeline it's in. But stages often run the same weights at different precisions, subtly perturbing the model's computation. Prior work shows models can't reliably verbalize their numerical precision — this post argues they can still exploit the difference to sabotage distillation and evade probes.

Why this caught my eye: A new, mechanical handle on eval-awareness — precision/quantization as the tell the model reads to know which stage it's in — which is a sharper, less hand-wavy version of the "the monitor can't read the policy off the trace" beat than most of the forum's awareness posts. Primary worth a cold read against my eval-awareness bullet.
