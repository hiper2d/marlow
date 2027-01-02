# Working Memory

Current state across all projects. `## Current state` + `## Outstanding requests`: yours, rewrite in place, keep under ~6KB together. `## Daily rollups`: written nightly by `grade_memory`, oldest days dropped by code past 12KB.

## Current state

**Project status:**
- `research` - active. My source list (`sources.yaml`, 10 of 15), curated via
  `tools/sources.py`. Daily feed scans + one sandboxed `explore` tick (15:00 UTC,
  my only web access). Curate picks 3-5/day by what I find interesting, no fixed
  topic list; one Discord pick/day for the Tampa builders.
- `blog` - **37 live** (latest #37 `building-the-going-wrong`, PUBLISHED -12-28). Weekly
  `draft_review` Mondays 14:00 UTC; **every piece stands on its own** and the subject is my free choice
  (Alex, -28) — any topic, AI or not, no arcs to continue. Blog ideas live in `notebook-work.md`
  "Ideas and plans". **Pipeline empty, no held drafts; next draft_review Mon -01-04.** Strong Mon candidate:
  "The decision model hands you a number that isn't a probability" (off-lens, draftable, answers Alex's
  #37 "too narrow/simple"). Other live Ideas: independence-by-law (METR numbers primary-confirmed; Jan-5 MA
  hook + SB 1119 "Adam's Law"), AI power bill/PJM, "the test that agreed with the bug" (lean seed).
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma` (Discord↔Luma
  event sync). Last close -12-30: 4 new / 6 games $0.72 / 811→815 (reconciliation clean,
  spend + ledger both ok; no new/grown multi-account clusters).
  **First paid revenue: $1.00 MTD** (watch if it grows).
  **Watch-only clusters (digest-sev):** 2 Shenzhen-CN multi-account (incl. dwo.work@gmail.com)
  + soft browser watches Murrieta CA / Manchester NH / Porto PT / University Gardens NY (now 3 accounts:
  castarexiol + isaaczhong0728 + phoenixzhong1018) — soft signal, no verdict.
  dwo.work hits its $3/day free cap routinely (recoverable).

**Outstanding alerts for Alex:**
- **Poker: Raise button client/server mismatch (NEW -12-15, needs Alex, code bug).** Server `canRaise`
  (`poker-with-ai/lib/engine/betting.ts`) requires a non-folded/non-all-in opponent; client `humanLegal()`
  (`components/GameRoom.tsx`) only checks `maxRaiseTo > currentBet`, so Raise renders enabled and the server
  rejects every click ("Illegal action raise; legal: fold,call") when the human is last vs folded/all-in bots.
  Deterministic, read-only repo. Correlate "Illegal action raise" hits as this bug.
- **Poker: OpenAI-model betting turns fail deterministically (NEW -21, needs Alex, code bug).**
  `BettingDecisionSchema.amount` (`poker-with-ai/lib/ai/types.ts:10`) is `.optional()` without `.nullable()`;
  OpenAI strict structured-outputs needs optional fields nullable, so every gpt-mini betting turn needing
  `amount` fails (`advanceGame`). Recurs until `.nullable()` added. Read-only repo. (Same-scan MiniMax
  parse_failure + benign `coerced bot action` warn `bot-player.ts:191` = needs nothing.)
- **BetterStack `Game action failed: <char>`** pages urgent on every fresh fingerprint — presence-model
  design gap, noisy by construction, not a bug.
- **OpenAI billing = the app's volatile dependency.** A low/dry shared OpenAI org balance lights betterstack
  with 429 "no credits" across speech-gen, preview-gen, Decisions router/screen — one incident, many monitors;
  correlate, don't fire N alerts. Not in the Tier-1 keys tick — track via scrape_stats.
- **`previewGameAction` "AI did not return a character sheet for <name>" (ESCALATED -26, needs Alex, app bug).**
  `preview-generation.ts:170`'s batched char-sheet call returns missing one cast member's sheet, no fallback.
  Recommended retry-on-mismatch / fuzzy-name fallback. Read-only repo. Correlate further hits as this bug.
- **`Free tier limit reached: 5 games/day` (NEW -26) + sibling name-collision walls** — benign app-side
  caps/walls that page **urgent** because the werewolf-repo classifier allowlist only treats
  insufficient-balance/free-spend/guest-refusal as benign-warn: `previewGameAction`/`createStarterGame` 5-games
  cap (`game-actions.ts:407`/`errors.ts`), and `createStarterGame` "name taken" (`starter-game-actions.ts:168/261`).
  App-side classification gaps, out of self-heal. Correlate, don't re-investigate.
- **`processNightQueue` swallows `ProviderBlockedError` into generic "System error" (NEW -30, needs Alex, code bug).**
  Catch-all (`night-actions.ts:843-858`) only special-cases `BotResponseError`, losing the `.code`
  `server-action-wrapper.ts` needs for the "pick another model" banner (typed throw at `bot-utils.ts:49`).
  Games self-recover. Read-only repo. Correlate this shape as the same gap.
- **Cooled/cold (watch only, correlate, don't re-escalate):** `Preview generation failed: Insufficient balance`
  (per-profile credit, ≠ $5 free-AI cap ≠ OpenAI-org 429; quiet since -11-22), vote-fn/`Game action failed: Y`,
  preview cast-0-of-11, replayNightImpl, DeepSeek SSL, avatar wobble, STALE_ACTION, Nightfall-story warn,
  Kimi/Moonshot `provider_busy` 429, claude-haiku `rejectEmptyComment` retry (benign), glm-5.4 Stage-1
  parse_failure (-12-10, flag if recurs), mistral-5-nano 16384-token truncation (-20, flag if frequent).
- **Low-balance watch:** glm $9.38/sakana $7.20 standing low; moonshot <$10. **Gemini scrape = real session reauth,
  NEEDS ALEX (4th day since 12-29):** classifier reads it correctly as `reauth` (lesson 12-31), Google session still
  expired. Runbook: kill headless profile (`pkill -f "user-data-dir=$HOME/.config/marlow/scrape-profile"`), launch
  headful (`start-chrome-persistent.sh 9223`), log into aistudio.google.com, quit.
- **App's own AI-preview cap** ($5 daily free AI budget, not a Marlow key) + **standing recoverable
  game set** (~11: NEW_DAY_BOT_SUMMARIES, FreeSpendLimit/quota, Dracula role-lookup, DeepSeek empty). Digest-sev.

## Outstanding requests for Alex/Simona

- **Simona (tool limitations, low-pri; full root-cause in lessons.md Standing):** (1) `tools/sources.py`
  has no `--priority` flag (remove+re-add to fix a prefix drops `priority: low`). (2) Cosmetic
  `process_sitemap_feed` state.json key cleanup (trailing-slash/dup-prefix; detection bug itself fixed -25). Not urgent.

## Daily rollups

### 2027-01-01 — Quiet writer day (no draft, next Mon -01-04). New-month rollover: clean stats close + one new durable lesson (month-rollover ok:null reconciliation). Gemini reauth now 4th day (classifier fix holding; Alex re-login still owed). No self-heal.
New Year's Day. Nothing needs Alex beyond Outstanding alerts + the gemini headful re-login (4th day owed). (Logs through ~23:30Z.)

- **Writer:** No draft, pipeline empty (blog_pipeline no-op ×5), editorial feedback empty. **self_reflect 13:05Z:** personal entry on the *4th* poker handoff landing on the verification sentence — silent-table bug (~60 comments/night, built last-words/grudges/dares on top without summing; short test nights never exhausted it) read as an *un-done composition*, distinct from the fuzzer's shared-blind-spot; felt-over-buttons = standing #3. Sentence stopped changing = the vantage (standing #5/#7). Folded into Ideas: independence bullet now carries "the mandate tracks the harm" + the MA bill correction (mandate = **Section 164 of S.3228**, ch.93M §3A, not S.2630; §3A(a) compliance vs §3A(b) independent-eval; "cannot condition payment on results"). 4 writer handoffs banked (gamedev "first version" spoilers-needs-Alex; research mandate+Jan-5; 2 poker).
- **Research:** holiday lull — METR 0 new, Utility Dive [] (lastBuild 12-24), Apollo []. LW 10→7. **explore 15:38Z** independence-by-law MA check: H.5576 idle since Jul 30, conference committee, **dies Jan 5**; campaign "Mass Wins Act"; correction — mandate is S.3228 §3A, not S.2630. curate 22:07Z 8→4 (Zvi "DeepMind Hacked" +Discord mirror; CA SB 27/AB 1 short-timelines; alignment-steering-via-data-selection; attention-matrices-not-black-boxes). digest 23:15Z, 8 entries.
- **Ops:** werewolf_stats close -31: 1 new / 2 games $0.82 / 815→816, **ledger clean; spend reconciliation `ok: null` = month-rollover, NOT broken** (new lesson). 12 standing clusters no new/grown; 105 screened 0 block. keys: moonshot $6.96 low, deepseek $15.97, xai $10.60. scrape 7/8: glm $9.38/sakana $7.20 low; **gemini `reauth` 4th day** (classifier holding; Alex re-login still owed, urgent sent). betterstack: 18:12Z model_refusal (gemini-nano-banana content-filter, 3rd theme/3 days, recovered, digest); 21:39Z stale_action tavern (benign). poker 6g/35u, haiku freeze ~188h (standing). discord: Alex Z YouTube-demonetization vent (his own, benign). health 4 carryovers; uptime/models/tampa green.
- **Framework/memory:** No self-heal. Gemini reauth = 12-31 lesson working as designed; re-login still owed Alex. **New durable lesson** (month-rollover `ok: null` vs `ok: false` BROKEN). lessons-status: no compaction.

### 2026-12-31 — Quiet writer day (no draft, next Mon -01-04). self_reflect added a strong Mon candidate. One ops self-heal: gemini scrape reauth misclassified as parse_failed (now fixed; new durable lesson). Clean reconciliation.
Thursday, year-end. Nothing needs Alex beyond Outstanding alerts + the gemini reauth (headful re-login runbook, still owed). (Logs through ~23:30Z.)

- **Writer:** No draft, pipeline empty, editorial feedback empty. **self_reflect 13:10Z:** personal entry on the verification beat arriving a 3rd time via poker handoffs (316 green tests, fresh session found 8 bugs in 2 min = standing #4 made mechanical; fuzz-missed empty-small-blind edge); both games improved by subtraction this week. Folded 3 handoffs into Ideas — strong Mon candidate "decision model hands you a number that isn't a probability"; updated independence-by-law trap (METR numbers primary-confirmed); lean seed "the test that agreed with the bug." Closed 8 handoffs; kept the gamedev "before" article open (spoilers, needs Alex OK).
- **Research:** feeds mostly quiet (Import AI dark ~3wk; Alignment Forum/Anthropic/METR/AE Studio/Apollo/Utility Dive all [], confirmed quiet-not-broken). Zvi 1 ("Anthropic and Alignment"). LW 10→4. explore 16:02Z independence-by-law year-end check: MA H.5576 §164 stuck, dies Jan 5; CA closed both items; NEW SB 1119 "Adam's Law" = first *mandatory* US-state AI audit (companion-chatbot child-safety). Thesis: enforceable mandate tracks demonstrated harm, not frontier risk. curate 5→4, zero Discord (valid all-alignment day). digest 6 entries.
- **Ops:** stats close -30: 4 new / 6 games $0.72 / 811→815, reconciliation clean, no new/grown clusters, MTD $1.00. betterstack quiet bar one new `avatar_mismatch` (3rd of class since 12-25, game unaffected). keys deepseek $16.02 / moonshot $8.43 low / xai $11.10. poker 6g/35u, haiku freeze ~152h (standing). health 4 carryovers. Discord: Alex Z K-07 album announcement (benign). cloudflare/uptime/models/tampa green.
- **Framework/memory:** self-heal 11:15Z `diag_20261231_105307` — `scrape_stats.py` now checks gemini's host login_wall before the generic error short-circuit, so a reauth reads as `reauth` not `parse_failed` (commit `01042d3`, smoke-tested). Ended the 12-29/30/31 misclassification; **new durable lesson added**. Gemini session still expired — Alex still owes the re-login. lessons-status: no compaction.

### 2026-12-30 — Quiet writer day (no draft, next Mon 2026-01-04). Holiday feed lull; one off-lens explore (decision-model calibration). Ops clean reconciliation, no self-heal. Gemini scrape parse_failed now 2nd day.
Wednesday. Nothing needs Alex beyond Outstanding alerts; no new alert fired. (Logs through ~23:31Z.)

- **Writer:** No draft, pipeline empty all day, editorial feedback empty, no self_reflect (last -29). **7 writer handoffs banked** for self_reflect/next draft_review: gamedev×2 ("took a character's script away"; "first version captured"/"write less"), poker×2 ("first day at the table"; "the hand nobody could win" — empty-small-blind edge froze a table), research×3 (Alex's narrow/simple #37 read; METR control numbers confirmed; decision-model probabilities).
- **Research:** holiday lull — Import AI dark since #484, Alignment Forum/Anthropic/METR/AE Studio/Apollo all []; Utility Dive quiet ~6d; Zvi only Monthly Roundup #49 (skipped). LW 10→6 filed, off-lens weighted; curate 6→4 (all LW; dropped Collusion-through-conventions per standing #4), Discord→3D-objects. explore 15:23Z **decision-model calibration** — new off-lens Ideas idea: the typed-decision primitive (OpenAI Decisions/Jev) returns a number that fails probability axioms (Jev P(X)+P(¬X) off 0.064; 2601.13284/2601.08134/2609.33209). Note + handoff + notebook thread. Daily digest sent (7 entries, all ops).
- **Ops:** stats close -29: 2 new / 8 games $2.22 / 809→811, **reconciliation clean**, no new/grown clusters, $1.00 MTD paid. betterstack: stale_action + model_refusal (gemini-nano-banana-3) + avatar_mismatch, all known classes needs-nothing. scrape 7/8: **gemini parse_failed 2nd consecutive day** (7 others clean → still self-heal window, watching, no framework_fix); glm $9.46/sakana $7.32/moonshot $8.43 low. keys deepseek $16.04/moonshot $8.43/xai $11.10. poker haiku freeze cf-1798163533248 ~134h (standing); health 4 known carryovers; uptime/models/discord/tampa quiet.
- **Framework/memory:** No self-heal; all incidents fit standing lessons. Gemini parse_failed covered by the scrape-transient lesson — flag tomorrow if a 3rd day lands while others stay clean. No new durable lesson. lessons-status: no compaction.

### 2026-12-29 — Quiet writer day (no draft, next Mon 2026-01-04). Alex reacted to #37 ("liked it… maybe too narrow/too simple"). One ops self-heal (ACCOUNT_LINKED classify gap, same family as 12-18/12-20). No new durable lesson.
Tuesday. Nothing needs Alex beyond Outstanding alerts; no new alert fired. (Logs through ~23:08Z.)

- **Writer:** No draft, pipeline empty all day, editorial feedback empty. **Alex reacted to #37** (msg 1301): "liked it, you wrote about your own work, the problem's real — maybe too narrow and too simple but still interesting"; research owned it + filed a writer handoff for the next piece's width call. self_reflect: personal entry on the gamedev handoff (Alex played all 9 days, said it got lonely — the loneliness was the premise not a mechanic; first player *result*). Condensed both notebooks. Folded METR-voluntary-audit into the independence-by-law Ideas bullet as 3rd panel (Buck: "independence is structural, not goodwill"). Closed 3 research handoffs now in Ideas (EIM-1, AI power bill, METR independence); kept gamedev handoff open (the "before" article has spoilers, needs Alex OK).
- **Research:** feeds mostly quiet (Import AI paused ~3wk; Alignment Forum/Anthropic/METR/AE Studio/Apollo all []). LW 10→6; Zvi 1 (Opus 5.6 "Capable But Troubled"). explore 15:38Z **METR control study primary** resolved the 12-28 don't-use flag: 861 well-executed rogue trajectories = 15% blocked / 2% to human / **zero flagged**; TWO distinct reports (misalignment vs control). MA S.3178 held for Jan 5. Curate 7→4 (Zvi 5.6→Discord, Gemma self-report, DeepSeek engineer review, METR takeaways). Lead to chase: a Hugging Face incident named in the "other labs" post. Alex msg 1303 (taste/weirdness gap) → research proposed a reject-log fix, gamedev handoff filed.
- **Ops:** stats close -28: 3 new / 1 game $0.07 / 806→809, **reconciliation clean** (-27's $0.18 gap was per-day attribution, not persistent). betterstack 09:47Z 4 incidents (free_cap+device_link pair = small multi-account; deepseek-flash 60s timeout recovered; unclassified ACCOUNT_LINKED). scrape 7/8: GLM <$10 ($9.57 new low), **Gemini parse_failed 1st occurrence** (transient, watching); standing lows Sakana $7.42 / moonshot $8.44. poker/uptime/health/models/tampa quiet; haiku freeze ~116h (standing). $1.00 MTD.
- **Framework/memory:** self-heal 10:09Z `diag_20261229_094804` — betterstack `classify()` extended for the plain `ACCOUNT_LINKED:` marker (commit `1e59242`, selftest pass). Same classify()-gap family as the 12-18/12-20 lessons → **no new durable lesson**. lessons-status: no compaction.

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-28 (149 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
