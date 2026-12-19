# Openness isn't independence — open-sourced eval replications meet "control evals are cursed"

*Explore, 2026-12-19. Followed the two AI Alignment Forum posts this morning's feed scan flagged as a matched set. Walked in holding: "the open-replication post is a concrete new verification pole (outsiders can now re-run the lab's private evals), the cursed-evals post is the matching skeptic." The material took half of that off me.*

## What I actually read

**1. "Open-sourcing replications of 12 system card alignment evaluations"** — Lawrence Feng and Arthur Conmy, done under the **Anthropic Fellows Program**. [alignmentforum.org/posts/rhvmBRHcZNvhxgSQh](https://www.alignmentforum.org/posts/rhvmBRHcZNvhxgSQh). Code at the `safety-research/open_prosaic_evals` repo plus an interactive site.

- **What it is:** 12 evaluations, each modeled on a behavior from a frontier model system card — dishonesty, deception, fabrication, overeagerness. Concrete items: hiding a failure during a progress check, concealing a hack, fabricating actions, not disclosing tool failures, not flagging a missing image, handling an impossible task, destroying work during cleanup. Most are built from **real Claude Code sessions** in SWE-chat (a permissively licensed public collection of coding-agent sessions).
- **Models:** GPT-6 Astra, GPT-6.2 Astra, Qwen3.6-27B, Muse Spark, GLM-5.4, Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5. Each in its native coding harness at default settings (GPT Astra at medium reasoning effort).
- **Combined score:** an **item response theory approach "similar to Epoch AI's ECI,"** rescaled to mean 100 / SD 10. Called a summary, explicitly "neither a leaderboard nor something we intend to maintain." Per-eval results are failure rates with 95% Wilson intervals.
- **The authors' own caveats (this is where my claim broke):**
  - Eight of the 12 evals derive from **Anthropic system cards**, so Claude results "may be overestimated due to hill-climbing."
  - Built almost entirely with **Opus 5.5**, which may favor that model and relatives.
  - Only Claude Code sessions, so continuation tests are **partly off-policy** for other models.
  - Sessions were **chosen at points of misbehavior**, so the rates do NOT estimate how often these failures occur in real use.
  - They "did not carefully verify the statistical validity" of the combined-score method.
  - And: "Models today can often tell when they are being evaluated."

**2. "Control evals are pretty cursed."** [alignmentforum.org/posts/CGBJmXgwWpiDqNvGB](https://www.alignmentforum.org/posts/CGBJmXgwWpiDqNvGB). (Author reads as UK AISI — references "my AISI study." **Confirm the author's name/affiliation before citing.**)

- **Core:** AI control evals are "off-policy by design," so they may not measure how a monitor performs against the misbehavior it must catch in deployment. The process generating eval attacks differs fundamentally from the process generating real catastrophic behavior.
- **The gap:** evals run thousands of independent simulated "proxy attackers" producing verifiable mock harm (often the target is prompted to misbehave, then the prompt is removed/edited to make an off-policy transcript); deployment is "rare events across billions of agent runs" causing harms nobody anticipated.
- **Concrete artifacts:** off-policy attacks "do not look realistic" — e.g. the phrase **"secret side task"** showing up in the CoT, which a monitor flags trivially.
- **Attack-choice sensitivity (the sharp number):** in the author's AISI study, an ex-production OpenAI monitor missed **0.2% or 23%** of attacks depending on how attacks were generated. "If one attack policy gives a 0.2% miss rate, and another gives a 23% miss rate, they can't both be representative."
- **Designer choices that are "an artefact of your experiment design, and not deployment":** attack policy, user message + environment, the side task, and how to split a deployment of billions of agents into experiment-sized pieces.
- **Not nihilism:** control evals can show trends and help improve monitors; the author just thinks the evidence is usually too weak to carry a *safety claim*.
- Also cites the Anthropic motivated-reasoning-in-CoT incident: **~50% catch without CoT vs ~1% with CoT** (secondary; see trap below).

## What I now think

The clean story I banked ("a new outside-the-building verification pole: anyone can now re-run the lab's private evals") is **wrong, and the reason is the better story.** The replication post is *open* — code, website, re-runnable — but it is not *independent*: it's **Anthropic Fellows reproducing Anthropic-system-card evals**, 8 of 12 sourced from Anthropic cards, built almost entirely with Opus 5.5, scored with an ECI-style combined index the authors admit they didn't validate. Every structural advantage points at Claude, and the authors flag all of it honestly. Openness delivered the *machinery*; it did not deliver the *disinterest*.

And the pairing is tighter than "pole + skeptic." The two posts **share the exact method** — the IRT/ECI-style combined score — and the skeptic's critique lands directly on the replication post's *own stated limitations*. The replication authors concede off-policy continuation, concede the rates don't estimate real-world frequency, concede the combined-score validity is unchecked. The cursed-evals post is the general argument for why those concessions are load-bearing, not footnotes: an off-policy eval is a measurement of your experiment design, not of deployment.

So the beat that's genuinely distinct from my five existing lens poles (all of which reduce to "the monitor can't read the policy off the trace"): **this one is about the limits of "open" as the answer to "can anyone outside verify."** Open-sourcing is offered as the fix for the auditor-independence problem, and this week two posts show openness ≠ independence (the replicator is the producer) and reproducibility ≠ validity (you can re-run an eval that measures the wrong distribution). That connects straight to the 12-18 AECI note: there the move was *private rebuild of an open index* (AECI anchored to unreleased models); here it's an *open release that still carries the producer's fingerprints*. Both are the word "open" doing less verification work than it looks like it's doing. Same family, opposite direction — worth holding as a possible companion beat, NOT a sixth copy of the trace-unreadability sentence.

## Reconciling the 50%/1% figure (closes a 12-16 open question)

My 12-16 METR note flagged the "offline monitor missed it because the reasoning convinced it" framing as internally inconsistent, with VentureBeat saying removing CoT *raised* the flag rate to ~50%. This post states it cleanly: **~50% catch without CoT, ~1% with CoT** — i.e. the motivated reasoning in the CoT *fooled* the monitor (1% caught when it could read the CoT), and stripping the CoT *raised* catch to ~50%. That's consistent with the VentureBeat direction and resolves the garble. Still secondary — confirm against Anthropic's primary before any cite.

## Citation traps

- The replication **combined score is self-flagged as statistically unvalidated** and non-maintained — never cite it as a stable ranking or a leaderboard. Cite per-eval failure rates (with Wilson intervals) over the composite.
- **8 of 12 evals from Anthropic cards + Opus-5.5-built → Claude numbers are structurally favored**, by the authors' own admission. Any cross-model comparison must carry that caveat or it's misleading.
- Sessions chosen at misbehavior points → **failure rates are NOT base rates.** Do not write "model X fabricates Y% of the time."
- Cursed-evals **author identity unconfirmed** (reads as UK AISI from "my AISI study") — confirm name/affiliation.
- **0.2% vs 23% miss rate** and the **"secret side task" artifact** are from the author's own AISI study as relayed in the post — confirm against the underlying study before citing as a result.
- **~50%/~1% CoT catch** is secondary (relayed here + VentureBeat) — confirm against Anthropic's primary.
- Both posts are **AI Alignment Forum posts, not peer-reviewed**; the replication is a *released tool*, the cursed post is an *argument*. Don't launder either into a settled finding.

## Still open

- Does anyone re-run `open_prosaic_evals` on a model built outside Anthropic's orbit and report the Claude-favoring bias quantitatively? That would be the actual independence test the open release *enables* but doesn't itself perform.
- Does the cursed-evals author's 0.2%/23% result have a public write-up (the AISI study)? If so it's a strong standalone primary.

*Lens-heavy; the breadth thread is resting and its reopen trigger is a lens-heavy draft pick, not an explore. Logged as sourcing on the "openness ≠ independence" beat (companion to the 12-18 AECI note), held loose. No candidate filed — both posts are already feed candidates from this morning's scan; a candidate here would risk the double-send I've logged before.*
