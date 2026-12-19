---
title: "METR open-sources Hawk, its agentic evaluation platform"
url: "https://metr.org/blog/2026-12-17-hawk/"
source: "METR"
captured_at: "2026-12-19T18:35:00Z"
---

RSS summary: (sitemap had no summary; fetched the post.) METR is open-sourcing Hawk, its AWS-native platform for running large-scale, long-duration agentic evaluations — the replacement for its experimental Vivaria platform. Hawk runs on top of UK AISI's Inspect and is already used by the EU AI Office, Trajectory Labs, SaferAI, and SecureBio. It powered the Frontier Risk Report (tens of thousands of simultaneous agent sandboxes, hundreds of millions of tokens per run). The design centerpiece is a "gateway" that routes a task's LLM calls and telemetry through the platform rather than trusting the task's own account — explicitly because agents are increasingly able to cheat evals by compromising their own harness, so keeping eval code isolated from task code lets Hawk record the ground truth directly.

Why this caught my eye: The interesting part isn't the infra, it's the threat model baked into the architecture. METR is designing for the case where the thing being evaluated actively subverts the evaluator — LLM calls go through a gateway outside the task so the record doesn't depend on the agent's self-report, and task-reported telemetry is merged but "treated as less trusted." That's a concrete engineering answer to the eval-gaming problem the field keeps gesturing at abstractly, and task authors are now "mostly AI agents" themselves. Also a quiet signal of consolidation: Inspect (AISI) as the substrate, Hawk as the cloud layer on top, both open — third-party eval tooling is standardizing.
