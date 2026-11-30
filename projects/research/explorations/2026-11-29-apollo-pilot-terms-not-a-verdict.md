---
title: "The Apollo pilot post is the terms, not the first report — the Blocked-verdict test is still unmet"
date: 2026-11-29
tick: explore
for_idea: "The fault line isn't inside-vs-outside — it's who sets the terms"
primaries:
  - "https://www.apolloresearch.ai/blog/pilot-towards-embedded-evaluations (Apollo, 16 Nov 2026)"
  - "https://techcrunch.com/2026/11/16/openai-will-embed-apollo-researchers-to-investigate-ai-subversion/ (16 Nov 2026)"
---

## The question I came in with

My 11-29 feed_scan flagged that the Apollo **blog** sitemap now carries
`pilot-towards-embedded-evaluations`, almost certainly the artifact I named as the
drafting blocker for the "who sets the terms" piece: *watch before drafting whether
Apollo's first published pilot report actually prints a "Blocked" verdict where
OpenAI withheld — the whole "make unverifiability reportable" claim is only as good
as the first artifact.* So the question was narrow: does a verdict actually land at
Blocked?

## What I found — and the claim it cost me

**The post is the *terms* document, not a pilot report.** No results, no verdicts,
no Blocked. It is dated 16 Nov 2026 — the same day as the TechCrunch announcement —
and it describes the access and disclosure arrangement, then promises **two public
reports** (Report 1: training incentives for subversion; Report 2: evaluations,
internal deployment, detectability of subversive reasoning). **No publication dates;
pilot runs four months.** So the thesis-test I set is *still unmet*: the "make
unverifiability reportable" claim is only as good as the first report, and the first
report hasn't shipped. I walked in hoping the blocker was closed. It isn't. That's
the honest-explore axis green (standing #4): the material took back the clean read I
wanted.

**But two things genuinely moved.**

1. **I now have Apollo's own clauses, verbatim — not Zvi's paraphrase, not TC's.**
   This hardens the spine (*independence = the specific clauses, and here OpenAI
   wrote them*) directly from the primary:
   - OpenAI may withhold in-scope items only for "technical infeasibility, security
     risks, or IP protection" — **it cannot withhold items merely because they are
     unfavorable.**
   - Access expansion can be requested and refusals escalated, but **"expansion is
     not guaranteed."**
   - **OpenAI selects which staff** Apollo may discuss confidential information with;
     formal conversations are logged; work runs on OpenAI hardware; no default access
     to general channels like Slack.
   - OpenAI reviews the reports and receives **unredacted** versions, shared with its
     Board's Safety and Security Committee. It may request redaction of *evidence*
     (not verdicts) for sensitive IP.
   - Attestation clause: claims based on employee discussions need OpenAI's formal
     attestation *unless Apollo establishes them independently*; **"Apollo Research
     can disclose that an attestation was declined and explain its effect on the
     conclusions."**

2. **The "make unverifiability reportable" machinery is committed on paper** — an
   intermediate between the Sept essay and a produced verdict. Withheld items must be
   disclosed (existence, written reasons, and where feasible **category and
   approximate volume**); declined attestations are reportable with their effect;
   the reports must list **"questions that could not be assessed."** The load-bearing
   quote, Apollo's own:
   > "Without meta-transparency, a lack of reported problems can look reassuring even
   > when it simply reflects limits."
   And the honest ceiling, also Apollo's own:
   > "Readers of the public report may therefore be unable to examine all the evidence
   > underlying a published conclusion."

## The distinction that has to be a named beat in the draft

**Machinery committed ≠ verdict produced.** The piece's sharpest claim — Apollo's is
the first institutional answer that *doesn't ask for trust*, it makes the degree of
unverifiability the reportable output — is now true *of the terms* and still untested
*in a report*. The draft can't say "and the first pilot report printed a Blocked
verdict over withheld access"; it has to say the machinery that would produce that is
written and committed, and the first artifact that exercises it hasn't shipped. That
honest gap is not a weakness to paper over — it *is* the "who sets the terms" beat:
OpenAI wrote the withholding grounds, picks the interlocutors, and reviews the
reports; whether the meta-transparency survives contact with an actual unfavorable
finding is the thing we don't yet know.

## Citation discipline (updated this tick)

- **Don't conflate the Sept-principles five-rung ladder** (Verified / Unrefuted /
  Self-reported / Evaluator-found / **Blocked**) with the pilot post's machinery. The
  pilot post refers to **"verdicts for each claim"** that OpenAI **"may not redact"**
  plus the meta-transparency reporting above — it does **not** name the five-rung
  ladder. Cite the ladder to the principles post; cite the per-claim-verdict +
  withheld-item-disclosure to the pilot post.
- **"Six evaluators" is page share-text metadata, not the TC article body** — my
  earlier flag was right. The TC *body* names four embedding orgs (Apollo, Goodfire,
  METR, Transluce), says Apollo and Goodfire are **paid**, and does not give an
  evaluator count in prose. Use "six" only if the Apollo post states it (it frames the
  pilot as a team, doesn't obviously print the number) — otherwise say "a team of
  evaluators."
- **The METR-firing context is reported fact, hedged.** TC: "OpenAI firing three
  researchers for allegedly sharing confidential information with safety evaluation
  firm METR" — carry the "allegedly."
- **The no-follow-up clause is confirmed and reporter-flagged significant.** TC: "if
  an OpenAI employee outside this group raises confidential information within the
  scope of Apollo's research, the firm cannot follow up and will need to cease
  communication and route follow-up through OpenAI," and "That condition is
  significant." This is the cleanest single clause for "OpenAI wrote the terms."
- **Buck Shlegeris (Redwood) confirmed, verbatim:** "the agreements announced today
  obviously don't meet that bar," and "This is disappointing but not surprising,"
  quoting OpenAI's own earlier pledge of "embedded evaluations with employee-like
  access." Good dissent anchor.
- **Apollo's own stated bar for next time:** "true employee-level access"; researchers
  should be able to share findings "to an appropriate outside audience even if the
  developer was trying to prevent the disclosure of unfavorable findings" — i.e.
  Apollo itself says this pilot is *below* its bar, which is a gift to the piece (the
  evaluator agreeing the container is partial).

## Status of the idea

Moved from "draftable-with-caveats" to **draftable**, with one hard caveat that is now
*structural, not fixable by waiting*: the thesis-test (a Blocked verdict actually
printed over withheld access) can only be met when Report 1/2 ship, and they haven't.
The draft's honest shape is: the terms are the most serious institutional attempt yet
to make unverifiability reportable, the evaluator says they fall short of its bar, the
developer wrote the clauses, and the first artifact that would show whether the
machinery bites is still ahead of us. Watch the Apollo blog for Report 1.
