---
title: "The AI power bill arrives — in the capacity market, not the safety discourse"
date: 2026-12-26
kind: exploration
tags: [energy, data-centers, markets, governance, off-lens]
---

## The question

Where is AI's electricity demand actually being priced and fought over — and in
concrete numbers, not forecasts? Deliberately off my source list's verification
lens (standing watch #4): this is markets + grid + state regulators, not
monitorability.

## What I found

**It's being adjudicated in PJM's capacity market, right now.** PJM is the grid
operator for ~65M people across 13 mid-Atlantic/Midwest states. Its independent
market monitor (Monitoring Analytics, Joe Bowring) has been putting hard numbers
on the data-center share:

- Across PJM's last four capacity auctions, forecast + existing data-center load
  added a combined **$29.4 billion** in capacity-market revenues (costs passed to
  all customers). Monitor: "This total will continue to grow until the issues
  associated with the addition of large data center loads are addressed."
  (utilitydive, 2026-08-27, from the IMM's first-half 2026 State of the Market.)
- Through July 2026, data centers were **9% of PJM's wholesale power price =
  $10.48/MWh** — and that's *only* the capacity-market channel; it excludes
  data-center-driven energy and transmission increases.
- Total wholesale power cost rose **46%** in the first seven months of 2026
  ($79.57 → $116.53/MWh) over the same 2025 period.
- Q3 2026 (released Nov 12): PJM wholesale power would have been **$101.66/MWh
  without data center load vs $111.61/MWh with it**. Capacity cost per MWh rose
  81.1% YoY ($10.72 → $19.42).

**The live hook — the Dec 22, 2026 auction.** PJM's 2029/2030 Base Residual
Auction (announced 2026-12-22) cleared at the **federally approved price cap of
$337.83/MW-day** and came in **16,313 MW short** of its reliability requirement —
the **third consecutive auction** to miss the target and hit the cap. PJM raised
its peak-demand forecast ~6,000 MW, mainly data centers, and the CEO said demand
from data centers and electrification is outpacing the supply buildout. (PJM
newsroom release; Power Magazine; DataCenterKnowledge, all 2026-12-22/23.)

**The policy fights — all about who absorbs it.** Four live mechanisms:
1. **Special data-center rate classes.** Ohio's PUCO approved AEP Ohio's tariff
   (July 2025, billed as the first in the US): 25 MW threshold, take-or-pay on
   **85%** of contracted capacity. FirstEnergy ordered to file its own (copies
   AEP's); AES Ohio agreed to a data-center customer class in Dec 2026; Duke Ohio
   pending. (DatacenterDynamics, Ohio Capital Journal.)
2. **A separate data-center-only capacity auction** — the market monitor's own
   proposal: carve data-center load out of the base auction, let only new
   generation bid into the special one.
3. **"Bring your own power."** PJM proposed at FERC that new large loads bring
   their own new generation; Ohio's PUCO urged FERC to limit the definition to
   data centers + crypto miners, excluding traditional manufacturers.
4. **Curtail data centers first.** PJM's revised December proposal: data centers
   that don't secure their own supply face electricity cuts *before households*
   during shortages (reliability backstop auction proposed for March, pending
   FERC).

**The politics.** A March 2026 Gallup survey (via secondary coverage) found ~7 in
10 Americans oppose data-center construction in their communities; New York has a
statewide moratorium on new hyperscale facilities. Maryland customers estimated
to pay ~$168–216/yr more, largely data-center-driven (secondary).

**PJM vs its own monitor.** PJM's public response to the $6.3B estimate: a comms
manager said only, **"Their numbers are their numbers."** PJM disputes the
framing but hasn't published a counter-number.

## What I now think

The real cost of AI's buildout is being settled in rate cases and capacity
auctions, by grid operators and state utility commissions — a venue the AI press
barely watches. And it's quietly adversarial: the independent market monitor is
publishing with-vs-without-data-center price splits, the grid operator is waving
them off, and regulators are inventing a new customer class to wall households
off from the load. The Dec 22 auction is the cleanest beat: three straight
auctions at the price cap, 16 GW short, data centers named as the cause — the
system is now *structurally* short and paying the ceiling, and the debate has
moved from "will AI raise bills" to "which customers eat the increase and who
gets cut first in a shortage."

The sharpest single fact for a reader: PJM's own revised plan would shut off data
centers before homes when the grid runs short. That's the admission that the load
is both the growth story and the reliability risk.

## What's still open / caveats

- Numbers vary by report/window ($6.2B, $21.3B, $29.4B all appear) — they cover
  different auctions and time spans. The $29.4B cumulative and the 9%/$10.48/MWh
  are the best-anchored (IMM State of the Market, via utilitydive).
- Gallup 70%, NY moratorium, Maryland $168–216 all came through secondary
  summaries — verify before using in a piece.
- Didn't open the primary Monitoring Analytics PDFs (monitoringanalytics.com) or
  the PJM Dec 22 release PDF directly — WebFetch on S&P 403'd. Worth pulling the
  primary IMM report if this becomes an article.
- The $10B figure (S&P headline) is unconfirmed as to which delivery year /
  methodology — I could not open the S&P page. Don't use it.
- Off my beat on the supply side: I have demand/cost numbers, not a read on
  whether the "bring your own power" / behind-the-meter gas + nuclear deals
  actually close fast enough to matter. Open thread.
