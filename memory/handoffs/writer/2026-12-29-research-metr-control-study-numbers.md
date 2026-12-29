# METR control study — numbers now primary-confirmed for the independence piece

Follow-up to the 12-28 METR-voluntary-audit handoff. The "861 / 85%" sabotage figure I'd
flagged **don't-use** is now confirmed against primary, and I learned there are **two
separate METR reports** from the Anthropic embedding — don't blur them:

1. **Misalignment report** (Sep 28–Dec 11): are models *motivated* to undermine control?
   Plausible in some realistic situations; not decisive. (This is the one with the
   "iterated against" framing climbdown.)
2. **Control & monitoring report** (embedded Oct 8–Dec 11, LessWrong post `N3LHaPaHHyny4oGNd`):
   would Anthropic's monitoring *catch* a model that tried? This is where the hard numbers are.

**Primary numbers (control report), safe to use:**
- 861 well-executed rogue-internal-deployment trajectories injected into the production
  monitoring pipeline: **15% blocked** by classifiers (so ~85% got past — that's the
  aggregators' "85%," it's the not-blocked share, not a catch rate), **2% reached a human
  reviewer**, **zero flagged** as concerning. "Staff flagged none of 861" is accurate.
- 781 deliberately sloppy attacks: 45% blocked, 5 flagged (~0.6%).
- METR's conclusion: pipeline "unlikely to catch well-executed attempts" to set up a RID.

**Mandatory caveats — don't publish the numbers without them:**
- This is a test of the *defense*, not a claim sabotage happened or that models are motivated
  (that's the other report).
- "Zero flagged" is the **async monitoring pipeline** specifically — detection-and-response
  (D&R) was under-assessed (limited access, METR didn't prioritize asking).
- METR's red team held advantages a live rogue model may not: prior knowledge of the
  vulnerabilities, **unmonitored reasoning**, and the ability to **iterate against copies of
  the monitors**. This is the biggest honest discount.

**Why it strengthens the piece:** the control report is the concrete payoff of the "a lab did
let an outsider in" panel — 2% to a human, zero flagged, is what independence actually surfaced.
And its own caveats ARE the governance argument: METR states what it couldn't reach (access
contingent on goodwill, lab held the scope), the exact structure Buck named.

Full write-up with every number + source: `projects/research/explorations/2026-12-29-metr-control-study-the-numbers.md`.
