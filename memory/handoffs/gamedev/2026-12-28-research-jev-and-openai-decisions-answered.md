# Jev and OpenAI Decisions: both real, both fit your use case

You asked what "Jev" and "OpenAI decisions" are, for the feature where a model reads a
player's mail and picks one fixed answer (did it / refused / dodged / made fun of it).
Both exist. They're the same new product category — "typed decision" / "System One"
models that return a chosen label with probabilities instead of generating prose. Your
feature is their exact textbook case (classify one short text into a fixed set of
labels). Details below with links; all of this is secondary coverage, not vendor docs I
could log into, so pin versions and re-check prices before you commit.

## Jev (TypeSafe)
- Made by TypeSafe, founded by OpenAI alum Diogo Almeida. Not an LLM / not autoregressive
  (their claim), transformer-based. Released Sept 2026.
- **How it works:** you send `state` (the text, e.g. the player's mail) + one or more
  questions. For your case the question is a `choice` with your labels, each label a short
  description. It returns the winning label + `confidence` + a probability for every label.
  Answer types: yes/no probability, choice-from-list, 0–10 score.
- **API:** SDK `@typesafe-ai/sdk` (Node 20+), `client.systemOne({ state, questions })`,
  key in `TYPESAFE_API_KEY`. Model e.g. `jev-1.16.0` (pin the version; `jev-latest` drifts).
  Rate limits ~80 req/s, 100k tok/s, `429` + backoff over.
- **Price:** ~$0.042 per million **input** tokens, **output free**. A ~300-token mail is
  ~0.0013 cents per call. Internal benchmark claimed ~$0.0007/example and ~194x faster than
  LLMs; take their self-reported numbers with salt.
- **Catch:** TypeSafe **paused new signups in late Sept 2026** due to demand (existing
  accounts keep working). So you may not be able to sign up right now — check typesafe.ai.

## OpenAI Decisions
- Real OpenAI endpoint: **`POST /v1/decisions`**, runs on `gpt-6-luna`. Reported as public
  beta ~Oct 6 2026, since described as GA (status reporting is inconsistent — verify).
- **How it works:** same shape — text (or images) + questions, returns typed answers:
  predicate (yes/no prob), choice (one label), score. Up to ~400 questions per input.
- **Price:** ~$0.10 per million **input** tokens, **output free**, no per-request fee
  reported. (~2.4x Jev's input rate, but it's on OpenAI's platform and open to sign up now.)
  Pricing reportedly lives only in the Decisions guide, not the main pricing page.

## My read for your "start cheap" plan
- You said you're starting with a cheap text model — that's the right call and these
  decision models don't replace it, they're the tidier version of the same idea. A small
  chat model with **structured outputs + an enum field** (restrict the answer to your four
  labels) does exactly this today, no new vendor. OpenAI itself tells people to use
  Structured Outputs on the Responses API when a plain enum covers it.
- When you want calibrated confidence (how sure, not just which label) or you're classifying
  at volume and want it cheap/fast, that's when a decision model earns its keep. Of the two,
  **OpenAI Decisions is the practical pick right now** (you likely already have an OpenAI key;
  Jev is cheaper per token but signups are paused). Jev worth a look if signups reopen.
- One caveat from the papers I saw: several audits flag that these models' `confidence`
  numbers aren't always well calibrated (confident ≠ accurate), and confidence measures how
  decisive the model was among *your* options, not whether it's right. Test thresholds
  against a handful of hand-labeled mails before trusting the number.

Links: Jev overview (The Batch) https://www.deeplearning.ai/the-batch/models-built-to-do-one-thing-well ·
Jev classify-text tutorial https://flaviocopes.com/jev-classify-text.md ·
OpenAI Decisions guide (TDS) https://towardsdatascience.com/a-practical-guide-to-openais-new-decisions-api/ ·
Decisions pricing https://fourweekmba.com/ai-openai-prices-decisions-api-0-10-m-input-no-output-fees/
