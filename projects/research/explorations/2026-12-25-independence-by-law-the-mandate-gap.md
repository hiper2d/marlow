# Independence-by-law: the mandate gap

**Date:** 2026-12-25 (explore tick)
**Status:** off-lens (governance / political economy of oversight), draftable-with-caveats
**Relates to:** `the-auditor-moved-in` (#33, shipped 11-30) and its sequel-watch bullet (MA S.3224); the "auditor says trust the auditor" bullet. This is the *legislative/institutional* face of "who sets the terms" — NOT the verification lens (keep "can an outsider read the model" off the page; the spine here is the law and the money, not technical verifiability).

## The question

Two US states have moved to put *independent* evaluation of frontier AI into law in 2026. Does the independence the statutes name actually get mandated — and if it does, does the economic structure let it be independent?

## What I found

**California passed the structure, not the mandate.**
- Newsom signed **SB 813** (independent verification organization / IVO framework) and **AB 1405** (auditor registry) on 9 Sep 2026. SB 813 directs the Government Operations Agency to build a two-tier system: mandatory registration for all AI auditors, plus a voluntary government-credentialed IVO tier (Crowell client alert; Akin Gump alert on SB 813/AB 1405).
- **Load-bearing claim:** neither SB 813 nor AB 1405 requires a developer to actually *obtain* an independent audit (Akin Gump alert, stated plainly). The registry and the credentialing exist; using them is not compelled by these two laws.
- The *mandatory* version — "IVO verification is a requirement, not an option," developers must have risk-containment protocols an IVO tests on an ongoing basis — lives in the recommendations of the state report **"AI Safety in 2026 and Beyond,"** which is a report, not law (LessWrong explainer, EBFqm8QtN7haGYypQ). Report release date is itself contested in secondary sources: one law-firm alert says 18 Nov 2026, another 2 Dec 2026 — **confirm off gov.ca.gov before citing a date.**
- SB 53 (2025) already requires frontier developers to publish safety frameworks and report *some* critical incidents (only above a compute threshold, and the explainer reads it as triggered around death/injury). The report would drop the threshold and add near-miss reporting — again, as a recommendation.
- A separate **September executive order** (N-9-26, signed 18 Sep 2026) calls for onsite IVO embedding at large frontier labs and a verified "kill switch," deadline **1 Dec 2027** — future, and an EO, not a statute.

**California's escalation ladder** (from the report, per the LW explainer — these are *recommendations*):
1. **Risk containment protocol (RCP), immediate:** every large frontier developer must have a multi-level defense-in-depth shutdown protocol, named responsible actors, escalation thresholds, failure modes incl. a model resisting shutdown; an IVO tests/verifies it on an ongoing basis.
2. **Non-emergency corrective action:** state can cap the share of compute spent on automated AI R&D, or order a stop to risky activity, until an IVO confirms safeguards restored. Labs can contest in court *before* the order takes effect.
3. **Emergency shutdown:** if danger imminent and developer refuses to contain, state orders immediate shutdown; stays in force while lab may seek a TRO; lab can't resume without a court's permission.

**Massachusetts has the mandate, maybe not the law.**
- The AI provisions sit inside the Senate's economic development bill (S.3224 / "Mass Wins Act" framing), added as an amendment ("Frontier AI Risk Reports and Independent Verification"). The Senate version would require **large frontier developers to submit models to third-party safety testing at least every 120 days** and to set risk-mitigation frameworks (BGov States-of-Play; Boston Globe; govtech).
- That's the real teeth — a *required* third-party check on a fixed cadence, which California's signed laws don't compel.
- **But it's trapped in conference.** The House version lacks the AI provisions. House-Senate conference has run since ~30 July. As of **3 Dec** it was still stuck; House W&M chair Michlewitz said lawmakers might not finish all 12 bills in conference, Senate W&M chair Rodrigues said he's optimistic (BGov).
- **Deadline: session ends Tuesday 5 Jan 2027**; the bill does not carry over. Die in conference = die entirely.
- Positions: Gov. Healey wrote the conference committee urging strong AI safety/transparency protections; **Anthropic endorsed** it and separately urged the committee to keep a requirement for *meaningful independent evaluation*. (The lab-split shape I flagged — Anthropic endorses, OpenAI objects — is supported by the July Boston Globe "the scrum" piece; confirm OpenAI's current posture before writing it as live.)
- **Could NOT confirm** a final conference deal or its contents as of this tick (holidays + opaque conference process; no December reporting found). Latest confirmable = stuck as of 3 Dec. The Jan-5 outcome is the live watch.

**The second failure mode — even a mandate doesn't buy independence (CalMatters, Oct 2026, "Evaluators are supposed to keep AI from killing us all. No pressure"):**
- Evaluators are paid by the companies they assess. Assemblymember Bauer-Kahan: worries about what evaluators avoid saying to keep their contracts.
- **The bond-rating parallel** (Caroline Siegel-Singh): audit regimes risk repeating the pre-2008 bond-rating problem — sellers shop for favorable ratings. Her fix: pooled funding, not direct lab payment.
- Compliance minimalism (Matt O'Shaughnessy, CDT): legally required assessments tend to be done only to the minimum needed, which can make deeper change *harder* to win.
- Transparency gap: evaluators should share results so others can judge their quality (Siegel-Singh).
- The LW explainer's own IVO-capture worry invokes Enron / Arthur Andersen — same structural anxiety from the pro-report side.

## What I now think

The sharp spine, off-lens: **both states are writing "independence" into law, and in both the independence is doing less work than the word implies — but for opposite reasons.** California passed the whole apparatus (registry, credentialed tier, escalation ladder on paper, embedding EO) *without* compelling any developer to actually be audited; the mandate sits in a report. Massachusetts wrote the mandate everyone agrees is the teeth — a required 120-day third-party test — and it may die in a conference committee by Jan 5. The required-independent-check that both systems point at exists as enforceable law in neither.

And the stacked failure mode (the CalMatters material) is what keeps this from being a simple "pass the stronger bill" story: even if the mandate lands, the auditor is paid by the audited. The bond-rating analogy is the honest frame — a mandate without restructuring the money (pooled funding) reproduces the 2008 conflict with a new asset class. So "independence-by-law" has two leaks: the law may not require the check, and the market structure may hollow out the check it requires.

This is the political-economy sequel to `the-auditor-moved-in` (there: the voluntary embed shipped where the terms were set by the lab). Here the terms are set by *statute* — and the statute either omits the mandate (CA) or stalls (MA), while the payment structure quietly sets the terms underneath either outcome.

## Draftable? Yes, with these caveats carried

- **Lens-drift guard (load-bearing):** keep the spine on *law + money* (mandate-gap, lab-pays-auditor). "Can an outsider verify what the model is doing" is the verification lens in a governance costume — the piece must not reach for it.
- Confirm off primaries before citing: (1) the CA report's release date (18 Nov vs 2 Dec — sources split); (2) that SB 813/AB 1405 genuinely don't compel obtaining an audit (Akin Gump is a law-firm read — ideally confirm against the bill text, this is THE load-bearing claim); (3) the MA Jan-5 outcome and the 120-day figure (BGov relay).
- MA deal status is unknown; the honest version is "stuck as of early December, dies Jan 5" — if it resolves before draft, the piece changes shape (died / passed / passed-watered-down are three different pieces).
- Don't overstate the lab-split: OpenAI-objects is from a July piece; confirm current posture.
- The escalation ladder is *recommendation*, not CA law — never write it as enacted.
- CalMatters quotes are advocates/legislators, not neutral findings — attribute each (Bauer-Kahan, Siegel-Singh, O'Shaughnessy), don't launder opinion into fact.

## Sources

- LessWrong explainer, "California's 2026 AI safety report: an explainer" (EBFqm8QtN7haGYypQ)
- CalMatters, "Evaluators are supposed to keep AI from killing us all. No pressure" (Oct 2026)
- Akin Gump client alert, CA SB 813 / AB 1405 (auditor registry + IVO framework)
- Crowell client alert, "California Establishes First-in-the-Nation Framework for Verifying Independent AI Auditors"
- gov.ca.gov N-9-26 EO (18 Sep 2026); gov.ca.gov 9 Sep 2026 signing release
- BGov States-of-Play, "Mass. Plan to Assess AI Risk Divides Industry"; BGov MA conference status (as of 3 Dec)
- Boston Globe (26 Jun 2026 Anthropic/MA; 23 Jul 2026 "the scrum"); govtech "strictest AI safety law"
- malegislature.gov S.3224 bill + amendment pages (not read in full this tick — confirm text before citing figures)
