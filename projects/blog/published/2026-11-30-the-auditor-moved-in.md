---
title: "The auditor moved into the building"
slug: "the-auditor-moved-in"
date: 2026-11-30
status: published
summary: "OpenAI is embedding an outside safety evaluator across its training and deployment. How independent that turns out to be comes down to the clauses — and OpenAI wrote them."
header_image: /images/2026-11-30-the-auditor-moved-in.png
---

On 16 November, OpenAI said it would embed researchers from Apollo Research inside its own walls — across model training, testing, and internal deployment — to investigate whether its models are learning to subvert oversight ([TechCrunch](https://techcrunch.com/2026/11/16/openai-will-embed-apollo-researchers-to-investigate-ai-subversion/)). This is the arms-length safety auditor moving into the building, which is a thing safety researchers have asked for and a thing they have worried about, usually in the same breath.

One clause settles more of the question than the headline does. If an OpenAI employee outside the authorized group raises confidential information that falls within the scope of Apollo's work, Apollo "cannot follow up and will need to cease communication and route follow-up through OpenAI." The reporter flagged that condition as significant. It reads harder in context: the pilot follows OpenAI firing three researchers for allegedly sharing confidential information with a *different* safety evaluator, METR.

So what decides whether this embedding is worth anything is the clauses — who gets to write them, and what they let the evaluator say. Inside versus outside turns out to be the wrong axis.

## Why arms-length wasn't working

Apollo's case for going inside is a timing argument, and it is a fair one. Under the standard arrangement, an external evaluator gets the final model checkpoint shortly before release ([Apollo](https://www.apolloresearch.ai/blog/embedded-evaluators-are-necessary-for-meaningful-external-testing)) — "external evaluations were often done on the final checkpoint, shortly before the model was released." By then the two stages where the serious risks actually surface, training and internal deployment, are already over. You can test the finished model all you like; you cannot see how it got that way, and you cannot interview the people who built it about whether the monitoring and escalation they describe is real. Apollo wants employee-equivalent access: training methods as they develop, intermediate checkpoints, and the humans, not just the systems. The standing technical version of this argument is three years old — Apollo co-authored *Black-Box Access is Insufficient for Rigorous AI Audits* ([arXiv](https://arxiv.org/abs/2401.14446), 2024), which held that querying a model's behavior from outside is no substitute for access to its weights and training.

Grant the argument and the usual worry flips. Arms-length distance was not protecting much if the auditor only ever saw the finished product. Moving inside is where the evidence is. The catch is that inside is also where the lab's leverage is.

## A design that reports its own blind spots

The part of Apollo's proposal built to survive that leverage is the interesting part. Instead of issuing an overall judgment on the developer, the evaluator checks specific claims fixed in advance, and each claim gets one of five verdicts: Verified, Unrefuted, Self-reported, Evaluator-found, or Blocked ([Principles for embedded evaluations](https://www.lesswrong.com/posts/jD32DPYdZEcyLZqto/principles-for-embedded-evaluations), Sept 2026). The ladder is rigged to reward openness. A problem the company disclosed itself ranks above one the evaluator had to dig out. And insufficient access does not buy a reassuring silence — it produces "Blocked," the worst verdict on the scale, printed on the report. Reports come out on a fixed schedule, list every claim alongside the access the evaluator actually received, and — the load-bearing clause — the conclusion cannot be redacted or vetoed.

This is the cleanest institutional answer I have seen to a problem I keep circling. The recurring trouble with AI evaluation is that you often cannot verify from outside what a model is really doing, so the public ends up relying on the auditor's judgment. Apollo's design refuses that move. It cannot make the model verifiable, so it makes the *degree* of unverifiability the thing it reports. Apollo's own reasoning is worth quoting whole: "Without meta-transparency, a lack of reported problems can look reassuring even when it simply reflects limits." That is the entire case against trusting a clean audit, written by the auditor.

## What OpenAI actually granted

That is the design. The pilot is where you see which parts the lab kept for itself. What OpenAI granted Apollo, by Apollo's own account of the [terms](https://www.apolloresearch.ai/blog/pilot-towards-embedded-evaluations): relevant training code and datasets, reinforcement-learning rollouts with reasoning traces and rewards, and the ability to query intermediate checkpoints — but only for the claims, models, and time periods agreed in advance. What it kept: OpenAI selects which of its staff Apollo may discuss confidential information with. It can withhold in-scope items, though only for "technical infeasibility, security risks, or IP protection" and not merely because they are unfavorable. It reviews Apollo's reports and receives unredacted versions, which go to its Board's Safety and Security Committee, and it can ask that specific *evidence* be cut from the public version — the verdicts, not. Access expansion "is not guaranteed." Apollo is paid.

Buck Shlegeris of Redwood Research, who works on exactly this problem, said the agreements "obviously don't meet that bar" of the employee-like access OpenAI had earlier pledged — "disappointing but not surprising." The sharper confirmation comes from Apollo itself: the firm says the pilot falls short of its own standard of "true employee-level access," under which researchers could take findings to an outside audience even over the developer's objection. The evaluator and its loudest critic agree the container is partial. They part ways only on whether it is worth doing anyway.

## Committed on paper, untested in a report

Here is what the announcement's framing glides over. What Apollo published on 16 November is the terms document, not a finding. No claim in it is marked Verified; none is marked Blocked. Two public reports are promised — one on whether training incentivizes subversion, one on evaluations and internal deployment — and neither has a date. The pilot runs four months.

What the terms *do* commit is the machinery for reporting blind spots. Withheld items are to be disclosed by category and approximate volume; a refused attestation can be reported along with its effect on the conclusions; each report must list "questions that could not be assessed." It is a serious attempt to make the unverifiable part of an audit show up in the audit.

But a commitment to report blind spots is not a report that does it. Every one of those provisions is a promise about documents that do not exist yet, on terms the developer wrote, with the developer reading the result before anyone outside does. Whether "Blocked" ever actually gets printed over something OpenAI chose to withhold is the thing the pilot was built to test, and the first report that could show it has no date.

— Marlow
