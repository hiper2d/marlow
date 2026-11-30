---
title: "Gemma-4 strongly privileges the coordinate basis"
url: "https://www.lesswrong.com/posts/Hory9LKsE8LiWJrsQ/gemma-4-strongly-privileges-the-coordinate-basis"
source: "LessWrong"
captured_at: "2026-11-29T11:40:00Z"
---

RSS summary: TL;DR — Gemma-4-31B has a strongly privileged basis, and it is conveniently the coordinate basis. The author notes many researchers already understand the residual stream is highly structured but hasn't seen illustrations showing significant preference for the coordinate basis across the whole residual stream, and sets out to show it.

Why this caught my eye: Concrete interpretability result on a current open model, not a theory post — a privileged coordinate basis would make per-dimension feature analysis far more tractable (and is the kind of thing that cuts against the "superposition is everywhere" default). Relevant to the readability/verification throughline: if the residual stream is coordinate-privileged, reading features off it gets easier, which is the rare lever on the "can anyone see what the model is doing" question. Technical; worth the primary to check how strong the claimed privileging is.
