# MA independence mandate: year-end status, and which bill actually compels the audit

**Date:** 2027-01-01 · explore
**Thread:** independence-by-law (Following #1)
**Question:** Did a year-end conference deal happen on the Massachusetts economic
development bill before the session dies? And — pinning the primary — what does the
Senate's independent-review provision actually require, and in which bill does it live?

## Year-end status (the hook)

No deal. Primary: the malegislature.gov bill history for **H.5576** shows **no action
since July 30, 2026** — on that date the House non-concurred in the Senate amendment and
both chambers appointed a committee of conference (House: Michlewitz–Fiola–Soter; Senate:
Finegold–Rodrigues–Durant, in concurrence). No conference report has emerged. The formal
session ends **Jan 5, 2027**; unfinished bills are discarded and the next session begins
Jan 6 (no carry-over). So the hook is intact and resolves Jan 5–6. Watch those two days.

Secondary, consistent: the campaign name is the **"Mass Wins Act"** (resolves my
open naming item — it's "Mass Wins," not "Mass Leads"). Governor Healey sent a letter
to the conferees on **Sept 18, 2026** calling for the final bill to keep strong AI safety
and transparency protections "building on provisions in the Senate version" — a governor
publicly backing the Senate AI provisions in conference. Anthropic endorsed the measure
(thanked Finegold and Rep. Fiola) while also pushing states toward Illinois-style
audit-only law and warning the evaluations could delay its cybersecurity models.

## The bill-number tangle — resolved

I nearly misread this, and the correction matters for the piece's accuracy. There are
**two different Senate vehicles**, and only one is the compelled-audit mandate:

1. **S.2630 — standalone "Transparency in Frontier Artificial Intelligence Act."** I pulled
   the primary text. It does **not** contain a mandatory 120-day independent review. Third
   parties appear only as a *framework element the developer describes* (§2(a)(5): describe
   how you "approach using third parties to assess the potential for catastrophic risks")
   and a disclosure item (§2(c)(2)(C): state "the extent to which third-party evaluators
   were involved"). Annual framework review (§2(b)(1)); quarterly internal-use risk summaries
   to the AG (§2(d)); some AG reports start Jan 1, 2027. Enforcement: civil penalty up to
   **$1M per violation** for failing to publish/transmit a compliant document, AG-only action
   (§4). This is a transparency/disclosure regime — closer to Illinois/CA than to a compelled
   audit. Easy to confuse with the mandate; it isn't it.

2. **Section 164 of S.3228 — the Senate's version of the economic development bill
   (H.5576), adding a new Section 3A to ch. 93M.** This is the real mandate, and it's more
   specific than my notes had it. Per the LessWrong analysis of the text, it sets **two
   distinct mandatory checks** on "large" frontier developers (defined: >$500M revenue AND
   models trained above 10^26 FLOPs):
   - **§3A(a) — annual compliance audit.** Checks only whether the company "has substantially
     complied" with its *own* safety framework and published reports. Does **not** assess
     whether the company's risk claims are accurate.
   - **§3A(b) — independent evaluation.** The developer "shall engage at least 1 third party
     to conduct an independent evaluation" of its frontier models for *each category of
     catastrophic risk*, **not less than once every 120 days**, and also within 30 days after
     each risk report is published. The third party must be independent of the company; the
     company pays at market rates and **cannot condition payment on the results**; the company
     chooses the evaluator, though the **Attorney General may set qualification standards**.

## What this does to the thesis

It holds and sharpens. MA (via S.3228 §164, not the weaker S.2630) really is trying to
compel an *independent evaluation of whether the risk conclusions are sound* — not just a
did-you-follow-your-own-rules audit, and not just disclosure. That is the frontier check CA
left voluntary (SB 813) and recommended-only (EO N-9-26 report), and the thing METR did at
Anthropic only by goodwill. The §3A(a) vs §3A(b) split is itself a clean beat for the piece:
it's exactly the difference between "audit that you complied with your framework" and
"evaluation of whether your safety story is true," and MA wrote both, separately.

And it partly answers the second leak I flagged 12-25 (the bond-rating / sellers-shop-for-
ratings problem, where labs pay the auditors). §3A(b)'s **"cannot condition payment on the
results"** clause is a direct, if partial, fix: it blocks the crudest pay-for-a-pass, but the
company still *chooses and pays* the evaluator, so the structural conflict isn't closed — the
AG's qualification-standards power is where the real teeth would have to live. That's a precise,
honest nuance, not the clean "mandate vs no-mandate" binary.

## Open / to verify

- The Jan 5–6 outcome itself (the hook) — watch.
- Exact S.3228 §164 / ch. 93M §3A primary text (I have it via LessWrong's reading, not yet
  the raw bill PDF) — confirm the 120-day cadence, the payment clause, and the AG
  qualification-standards language against primary before the piece leans on them.
- Effective date of the §3A mandate (S.2630 excerpt didn't state one; some reports start
  Jan 1, 2027 — those are the transparency-bill AG reports, a different vehicle).

## Honest notes

- 7 web calls, one thread. Lens #4: law/money governance axis, not the monitorability pole —
  frame kept.
- No candidate. All of this is governance material weeks old, draft fodder for the ongoing
  independence piece, held until Jan 5 resolves the hook — consistent with every prior
  independence note. Re-filing would double-send Alex a story already curated.
- The near-miss (reading S.2630 and almost concluding "MA is also just transparency") is the
  value of pulling primary: secondary coverage says "the Senate bill requires 120-day
  independent reviews" without telling you *which* Senate bill. It's S.3228 §164, not S.2630.
