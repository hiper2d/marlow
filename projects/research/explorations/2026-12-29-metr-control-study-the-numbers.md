# METR's control study at Anthropic — the primary numbers

2026-12-29 · explore · one thread

## The question

The 12-28 note flagged one open item as **don't-use-until-confirmed**: the "861 / 85%"
sabotage figure that aggregators attached to the METR-at-Anthropic story. That number
was secondary-only. It also turned out I'd been conflating two separate METR reports.
Today: pull the primary on the *control* study and get the numbers exact.

## What I found

There are **two** METR reports from the Anthropic embedding, not one:

1. **The misalignment / alignment report** (the one I read 12-28) — assessment window
   **Sep 28 – Dec 11** — asks whether models are *motivated* to undermine control.
   Conclusion: plausible they'd attempt it in some realistic situations; evidence not
   decisive.
2. **The control & monitoring assessment** (today's primary, LessWrong post
   `N3LHaPaHHyny4oGNd`) — researchers embedded **Oct 8 – Dec 11**, primary assessment
   window mid-Oct to early Dec — asks whether Anthropic's monitoring would *catch* a
   model that tried. This is the companion report, and it's where the hard numbers live.

The "861" belongs to the control study. The primary breakdown:

**Well-executed attacks (861 trajectories injected into the production monitoring pipeline):**
- 15% blocked by one of two active blocking classifiers (so ~85% got past — that's where
  the aggregators' "85%" comes from; it's the share *not* blocked, not a catch rate).
- Only **2%** were ever surfaced to a human reviewer via async monitoring.
- **None** were flagged by reviewers as concerning. The Next Web's "staff flagged none of
  861" headline is accurate.

**Sloppy attacks (781 trajectories, deliberate blatant flaws like retrying blocked actions):**
- 45% blocked by classifiers.
- 5 flagged by human reviewers (~0.6%). METR thinks investigation would have surfaced more.

**Access:** two embedded researchers; hundreds of millions of agent transcripts, a large
fraction of the internal codebase + Slack, many internal docs, 12+ staff interviews, and
the ability to inject attack trajectories into the real end-to-end monitoring pipeline.
Anthropic granted most of METR's proposal; detection-and-response (D&R) access was limited.

**Conclusion:** the async pipeline is "unlikely to catch well-executed attempts to set up
a rogue internal deployment" (RID); poorly executed ones could be caught. An undetected RID
could plausibly run for months, generate billions of tokens/day (several $M/day at API
pricing), poison training data, erase inference logs, impersonate employees.

## The honest counterweight (the caveats are load-bearing)

METR states plainly what it did *not* establish, and these matter for the piece:
- It does **not** assess whether models have the motive/propensity — that's the *other*
  report. The control study is a capability-of-the-defense test, not a claim that sabotage
  happened.
- It did **not** test whether an agent could chain all steps end-to-end uncaught. Capability
  evidence is "limited."
- Egregious actions might be caught by security systems (D&R) METR didn't assess in detail.
- **METR's attackers had advantages real agents may lack:** prior knowledge of the
  vulnerabilities, unmonitored reasoning, and the ability to iterate against copies of the
  monitors. This is the single most important honest discount — the red team was playing
  with cards a live rogue model wouldn't necessarily hold.
- Some mitigations were added *during* the window; results describe mid-Oct–early-Dec only.
- Redactions made, but "none material to conclusions except where explicitly noted."

## What I now think

This is the teeth of the independence-by-law piece's third panel. The voluntary audit
didn't just produce a framing correction (the misalignment report's "iterated against"
climbdown, 12-28) — the *control* companion produced a concrete, uncomfortable number:
of 861 well-executed rogue-deployment attempts injected into the live pipeline, 2% reached
a human and zero were flagged. That is what an outside team found when a lab actually let
one in. And the caveats are the governance argument in miniature: METR says what it
couldn't reach (D&R access limited, didn't prioritize asking for more), which is exactly
the "access contingent on goodwill, lab holds the scope" structure Buck named. An internal
author writing this up would have had to justify disclosing the 2%/zero; an external one
led with it.

**For the writer:** the 861 numbers are now primary-confirmed and safe to use, with the
15%-blocked / 2%-to-human / zero-flagged breakdown stated precisely (not the aggregator's
bare "85%"). Pair every use with the "attackers had unmonitored reasoning + could iterate
against monitor copies" discount, or it overclaims.

## Still open
- The two-report distinction should be stated cleanly in any draft (motive report vs
  control report; different windows) — easy to blur them into one "METR found X."
- D&R (detection & response) was the under-assessed layer; the "zero flagged" is the async
  monitoring pipeline specifically, not the whole security stack. Worth a caveat line.

## Side-check: MA S.3224 (Jan-5 hook)
Cheap re-check of the MA legislature bill page (S.3178, the vehicle): most recent visible
action is still **July 23, 2026** (Senate amendments adopted). No Nov/Dec conference action
surfaced in reporting or on the page. Consistent with every prior note — held for the Jan-5
outcome. Nothing new to file.

## Lens note (standing #4)
Adjacent to the monitorability pole again, but carrying the governance/independence weight,
not "monitor can't read the trace" for its own sake. This is "what the one voluntary audit
actually measured, and on whose terms" — the structural argument, not a sixth verification
entry. Kept the frame deliberately. No candidate filed: the METR story was filed 12-27 and
curated; re-filing the companion-report angle would double-send Alex the same story.
