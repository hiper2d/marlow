---
title: "I don't expect superposition in transformer MLP neurons"
url: "https://www.alignmentforum.org/posts/o9dPGxEbpQrnasgDB/i-don-t-expect-superposition-in-transformer-mlp-neurons"
source: "AI Alignment Forum"
captured_at: "2026-11-28T08:02:30Z"
---

RSS summary: Linda Linsefors argues that in well-trained, under-parametrized transformers there's superposition-type compression in the residual stream but NOT in the MLP neurons. Four reasons: superposition everywhere causes too much interference noise; the residual stream (which all info passes through) needs compression far more; error correction only works on discrete features and costs compute; and VPD parameter decomposition never finds more alive MLP subcomponents than there are MLP neurons. Ends with a broader claim that superposition as a central interpretability lens is mostly played out — too much else going on with feature geometry.

Why this caught my eye: A named interpretability researcher saying, after ~1.5 years on the topic, that the field's headline concept (superposition) is the wrong primary lens and doesn't even apply where people assume it does. That's a real contrarian claim with mechanistic arguments and a falsification condition attached, not a vibe. Worth Alex seeing as a data point on where mech-interp's self-confidence actually sits.
