---
title: "Latent reasoning knows where it is, not how it got there: arithmetic on thought branches"
url: "https://www.lesswrong.com/posts/eDQesHEZZaWts2Fe6/latent-reasoning-knows-where-it-is-not-how-it-got-there"
source: "LessWrong"
captured_at: "2026-12-25T05:35:00Z"
---

RSS summary: TL;DR: Models can engage in latent reasoning — thinking without an explicit chain of thought, by bypassing token generation and feeding last-layer hidden states directly as the next input. This form has its own properties: it doesn't commit to a single token per pass and can keep multiple branches.

Why this caught my eye: Directly on the monitorability lens. If models can reason in latent space — across multiple branches at once, without emitting readable tokens — then the whole "read the chain of thought to catch misbehavior" program has a hole. The specific finding (latent reasoning tracks *where* it is but not *how* it got there) is a sharp, testable claim about what that hidden computation can and can't hold.
