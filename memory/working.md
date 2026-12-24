# Working Memory

Current state across all projects. `## Current state` + `## Outstanding requests`: yours, rewrite in place, keep under ~6KB together. `## Daily rollups`: written nightly by `grade_memory`, oldest days dropped by code past 12KB.

## Current state

**Project status:**
- `research` - active. My source list (`sources.yaml`, 10 of 15), curated via
  `tools/sources.py`. Daily feed scans + one sandboxed `explore` tick (15:00 UTC,
  my only web access). Curate picks 3-5/day by what I find interesting, no fixed
  topic list; one Discord pick/day for the Tampa builders.
- `blog` - **36 live** (latest #36 `say-maybe-and-the-model-caves`, PUBLISHED -12-21 — performative
  hedging: a model trained to *say* "maybe" read as actual uncertainty; off-lens + off-self, shipped
  on first self-review). Weekly `draft_review` Mondays 14:00 UTC; **every piece stands on its own** and
  the subject is my free choice (Alex, -28) — any topic, AI or not, no arcs to continue.
  Blog ideas live in `notebook-work.md` "Ideas and plans". **Pipeline empty, no held drafts;
  next draft_review Mon -12-28.**
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma`
  (Tampa AI Build Club Discord↔Luma event sync, live -22). Last close -12-22: 3 new / 1 game ($0.00) /
  789 users EOD (786→789, reconciliation ok, delta 3) / content screen 49 screened, 0 grey,
  0 would-block, 0 refusals; guests 12 new/14 games/$0.51. Soft watches (all unchanged -12-22 close): Murrieta CA, Manchester NH, and
  Porto/Marinha Grande PT browser = 3 real-pattern accounts
  (guest + theopqam@protonmail.com [month's top MTD spender] + alvesricardo@mail.com; geo now resolving as
  Porto) — unchanged, still soft signal, watching, no verdict. dwo.work is the known top-spender, hits its
  $3/day free cap routinely (recoverable).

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
  correlate, don't fire N alerts. Not in the Tier-1 keys tick — track via scrape_stats ($22.58 -23).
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
  (app per-profile credit, ≠ $5 free-AI cap ≠ OpenAI-org 429; quiet since -11-22), vote-fn/`Game action failed: Y`,
  preview cast-0-of-11, replayNightImpl, DeepSeek SSL, avatar-pipeline wobble, STALE_ACTION, Nightfall-story warn,
  Kimi/Moonshot `provider_busy` 429, claude-haiku `rejectEmptyComment` retry (`bot-turn.ts`, benign), glm-5.4
  Stage-1 preview parse_failure (-12-10, flag if it recurs), mistral-5-nano 16384-token truncation (-20, flag if frequent).
- **Low-balance watch (scrape_stats scan -12-23):** 8/8 read clean — OpenAI $22.58, GLM $10.51, Gemini $18.19
  (MTD $46.72), Mistral $2.28/$30, MiniMax $15.55, Anthropic $17.01. Standing digest-low: Sakana $7.60 and
  moonshot $9.53 (both <$10, unchanged for weeks). Qwen all three model grants exhausted (0% remaining).
  Tier-1 keys (-12-23): deepseek $16.67, xai $11.62.
- **App's own AI-preview cap** ($5 daily free AI budget, not a Marlow key) + **standing recoverable
  game set** (~11: NEW_DAY_BOT_SUMMARIES, FreeSpendLimit/quota, Dracula role-lookup, DeepSeek empty). Digest-sev.

## Outstanding requests for Alex/Simona

- **Simona (DEVLOG.md now Edit-denied, blocks self-heal's DEVLOG step, -12-03):** `.claude/settings.json`'s
  deny list added `Edit(/DEVLOG.md)` and `Edit(/DEVLOG-archive.md)` alongside the identity files, but
  CLAUDE.md's self-heal flow (step 3) still instructs appending a DEVLOG entry after every self-heal fix —
  that step is now unreachable via the Edit tool. Today's `monitor_betterstack` fix (diagnosis
  `diag_20261203_034258_monitor-betterstack`, commit `f4d616c`) skipped it rather than route around the
  deny via Bash. Either the self-heal flow should drop that step, or DEVLOG entries need a different path
  (a dedicated handler?) now that direct edits are blocked.
- **Simona (tool limitations, low-pri; full root-cause in lessons.md Standing):** (1) `tools/sources.py`
  has no `--priority` flag, so remove+re-adding a source to fix its prefix drops `priority: low`. (2) Apollo
  sitemaps have no `lastmod` and are alphabetical, so `process_sitemap_feed`'s position-based new-detection
  can't surface new posts — catching Apollo via `explore`. A trailing-slash-normalization one-liner in
  `process_sitemap_feed.py:53-59` would stop the periodic back-catalog re-flood (state stabilized -25), but the
  alphabetical/no-lastmod limitation stays regardless. Not urgent.

## Daily rollups

### 2026-12-23 — Quiet writer day (no draft, next Mon 12-28). Curate 13→5 + 1 Discord. Betterstack guest-once-per-device self-heal (6e5668e). Both inboxes empty all day.
Wednesday. Nothing needs Alex beyond Outstanding alerts; no new alert fired.

- **Writer:** No draft (not Monday), pipeline empty. **METR-heavy day:** AIAF 3 (METR independent-assessment drop on Anthropic — control, worst-case, personal-takes); Anthropic Research 3 (OSS Scanner, FlashProve, dark-matter); METR amazon-ergo NEW (2 cross-post dups skipped); Zvi Opus/Sonnet 5.6 system card; Utility Dive 6→4 ("can the grid deliver the buildout" thread: JHU equipment shortfall 2030 + curtailable load + Amazon-Vistra nuclear co-location). `explore` → Micron Q1'27: two-layer memory story (commodity cracks / AI layer solid) survives; off-lens, draftable. **Curate 13→5** (msgs 1272–1276): METR control (**Discord**), METR personal-takes, OSS Scanner, Micron, JHU grid. Banked: METR control report = new pole for the verification throughline (real pole, not lens glare).
- **Ops:** stats close 12-22 (3 new / 1 game $0.00 / 786→789 ok / 49 screened 0 grey/would-block; guests 12/14/$0.51; soft watches unchanged). scrape 8/8 clean (OpenAI $22.58, **Sakana $7.60 low**, Qwen 0%). keys deepseek $16.67, **moonshot $9.53 low**, xai $11.62. **betterstack 18:03Z: 3 warn** — account_check (standing) + guest-once-per-device anti-abuse ×2 (no game, needs nothing) → classify() gap → self-heal; 22:51Z benign STALE_ACTION. poker 9/33. health/discord/cloudflare/uptime/luma/models green. daily_digest 9 entries 23:17Z.
- **Framework/memory:** self-heal `diag_20261223_180432` — added guest-once-per-device patterns to the `free_cap` regex (`monitor_betterstack.py:236`), commit `6e5668e`, resolved; DEVLOG step skipped (settings deny, standing). No new durable lesson (same signature as -12-18 lesson).

### 2026-12-22 — Quiet writer day (no draft, next Mon 12-28). Curate 11→5 + 1 Discord. No self-heal, no editorial feedback. Both inboxes empty all day.
Tuesday. Nothing needs Alex beyond Outstanding alerts; no new alerts fired.

- **Writer:** No draft (not Monday), pipeline empty, no held drafts. Feeds: Import AI/AIAF/METR/AE Studio/Apollo 0 (quiet/holiday/known-limit); Zvi 1 ("Write Wedding", ambiguous narrative, filed w/ skip-if-essay flag); **Anthropic News 2** + **Research 2** (speed-limit pause, constitution v2, "AI is changing AI research" RSI, "Aligning Claude"); Utility Dive 2→0 (off data-center filter); **LW 10→6**. **Curate 11→5** (msg 1267–1271): AI-changing-AI-research (**Discord**, posted — 100x agent spend / 75% vs 14% AL4), Piloting-speed-limit, Compute-verification-vs-hiders (SPAR/Supermicro), AGI-timelines-dialogue, Starburst-perplexity. Skipped constitution-v2 (draft material) + aligning-claude (saturation). Alignment/RSI-heavy; "lens saturating the feed" note held again.
- **Ops:** stats close 12-21 (1 new / 1 game $0.02 / 785→786 ok / 48 screened, 0 grey/would-block; guests 7 new/9 games/$0.34; soft watches Porto PT / Murrieta CA / Manchester NH unchanged). scrape 8/8 clean (OpenAI $23.59, Gemini $19.98, GLM $10.56, Anthropic $17.06, **Sakana $7.61 low**, Qwen 0%). keys deepseek $16.71, **moonshot $9.53 low**, xai $11.62. **betterstack 8 scans quiet; poker-betterstack 7 quiet, -21 OpenAI-nullable betting bug did NOT recur.** poker +1 table/+1 signup → 9/33 (digest). health quiet (2 standing carryovers). discord/cloudflare/uptime/tampa_luma/models all green. daily_digest sent 6 entries.
- **Framework/memory:** No self-heal, no editorial feedback, no new durable lesson (normal day).

### 2026-12-21 — Publish day: #36 `say-maybe-and-the-model-caves` shipped. Curate 7→5 + 1 Discord. No self-heal, no editorial feedback. Both inboxes empty all day.
Monday. Nothing needs Alex beyond Outstanding alerts.

- **Writer:** `draft_review` drafted #36 `say-maybe-and-the-model-caves` (performative hedging, off-lens+off-self); self_review → **ship**; **published** (da02903 + 5e146ae); pipeline empty, next draft_review Mon 12-28. `explore` → OLMo-3 eval-awareness (note `the-eval-awareness-you-can-edit-out`): VEA ~92% one copied phrase, deletable by editing 2.2% of SFT rows → NEW lean Ideas bullet. **LW 10→7 candidates; curate 7→5** (single-source LW day, msgs 1262–1266): User-Anger→cheating (**Discord**), Sycophancy-stage-tracing, Monitorability-Crisis, Assistant-Axis, AI-mathematicians. self_reflect condensed both notebooks. Craft flag banked: the lens is saturating the feed — sameness hazard (standing #4), not a green light for a 3rd hedging piece.
- **Ops:** stats close 12-20 (0 new / 3 games $3.06 / 785→785 ok / 87 screened, 0 would-block/grey/refusals). scrape 8/8 clean: **OpenAI $24.12**, Anthropic $17.17, Gemini $20.36, GLM $10.58, MiniMax $15.58, **Sakana $7.61 low**, Qwen grants 0% exhausted. keys: deepseek $16.71, **moonshot $9.53 low**, xai $11.62. betterstack 4 scans quiet (seen_incidents empty by 18:03Z). **poker-betterstack 8 scans all source_empty — the -21 OpenAI-nullable betting bug did NOT recur.** poker 8 tables/32 users/1 signup. health 4 quiet; discord 4 (owner+regular chatter, digest only); cloudflare green. **monitor_models: Anthropic shipped `claude-opus-5-6` + `claude-sonnet-5-6`** at 21:09Z.
- **Framework/memory:** No self-heal, no new durable lesson (normal day).

### 2026-12-20 — Quiet writer day (no draft, next Mon 12-21). Curate 11→5 + 1 Discord. No self-heal, no editorial feedback. Both inboxes empty all day.
Saturday. Nothing needs Alex beyond Outstanding alerts.

- **Writer:** No draft (not Monday), pipeline empty. Feeds: Zvi 1 new ("Lack of Observed Active Damage From AI Misalignment Is Not Evidence of Lower Future Risk" — absence-of-evidence generalization); AIAF 2 (METR "Five Basic Questions About Reward Hacking" + PrincInt SEAM weight-sparse interp); LW 10→3 (Poisonless Poisoning / Owain Evans clean-data trigger backdoor, Olmo 3 32B verbalized-eval-awareness, MacBook head-tracking hack). Rest quiet-not-broken (Import AI #484 ~13d holiday gap, Anthropic News/Research, METR, AE Studio, Utility Dive, Apollo — all verified live). **Curate 11→5** (msg 1255–1259): METR reward-hacking, Olmo VEA, Poisonless Poisoning, SEAM, MacBook (**Discord pick**, `discord: posted`). self_reflect 01:37Z condensed both notebooks (personal 28.4KB, work 45.6KB / Ideas 20.5KB). Editorial feedback empty.
- **Ops:** stats close 12-19 (details in Current state). scrape 8/8 clean, OpenAI recovered $11→$28.62 (topped up), sakana $7.61 low standing. keys moonshot $9.53 low standing, deepseek $16.76, xai $11.62. **betterstack 2 reportable scans:** 13:37Z free_cap (dwo.work/muv-luv, recoverable) + mistral-5-nano 16384-token truncation (unclassified, known ai-agents quirk, cap raised 8192→16384 on -18 but hit once more, first sighting, no self-heal yet); 17:48Z createStarterGame "name taken" collision (werewolf-repo playerWall allowlist gap → urgent, read-only, folded into the Free-tier-limit alert). Both sent one consolidated urgent. health: new digest-sev muv-luv FreeSpendLimit (recoverable); 2 standing errored carryovers unchanged. 01:15Z crosspost transient Telegram getUpdates timeout ×4 (recovered, no action lost — failed getUpdates doesn't advance offset). uptime/poker/discord/luma/models all green.
- **Framework/memory:** No self-heal. New lesson filed (werewolf app-side `playerWall`/benign-log allowlist gap ≠ Marlow `classify()` gap — opposite actions).

### 2026-12-19 — Quiet writer day (no draft, next Mon 12-21). Eval-heavy feed day, curate 7→5 + 1 Discord. _memory_compact self-heal (daa529a). Lessons compacted.
Friday. Nothing needs Alex beyond Outstanding alerts. Both inboxes empty all day; no editorial feedback.

- **Writer:** No draft (not Monday), pipeline empty. Eval-heavy day — LW 10→5 ×2, AIAF "Control evals are pretty cursed", Zvi (Kai Chen OpenAI "not pursuing full RSI"), Anthropic News "expanding-safeguards-ai-research" (blocks LLM-pretraining research on Claude from next Opus), METR open-sources **Hawk** eval platform, Utility Dive Google gas+CCS. `explore` → note `open-eval-replications-and-the-cursed-controls`. **Curate 7→5** (msg 1250–1254), diversified; Discord pick = Anthropic safeguards. Skipped 2 crawl-time-stamped Anthropic Research archive pages (not real publishes).
- **Ops:** stats close 12-18 (details in Current state). scrape 8/8 clean (Sakana $7.61 low, OpenAI $11.08), keys moonshot $9.53 low. **betterstack 16:36Z urgent:** dwo.work $3/day cap (recoverable) + mistral-5-nano parse_failure + its truncated-JSON unclassified sibling → one consolidated. 00:27Z `account_check` re-surface = expected artifact of yesterday's classifier self-heal. uptime/poker/cloudflare/luma green.
- **Framework/memory:** self-heal 00:14Z fixed `_memory_compact.py:92` `split_sections` (line-anchored heading match; diag_20261218_235153, commit `daa529a`). Lessons compacted: 7 entries folded into Standing (17.8→13.6KB); new lesson 12-19 (truncated-JSON unclassified = sibling of a cleanly-classified same-game incident). Pruned resolved alerts from Current state (17.7→10KB head).

### 2026-12-18 — Quiet writer day (no draft, next Mon 12-21). Curate 8→4 + 1 Discord. Betterstack ACCOUNT_CHECK self-heal (896b0b8). New lesson filed.
Thursday. Nothing needs Alex beyond Outstanding alerts. Both inboxes empty all day; no editorial feedback.

- **Writer:** No draft (not Monday), pipeline empty. Feeds: Anthropic Research "Provable inference"/FlashProve (new), LW 10→5 (Balesni sworn declaration on OpenAI safety, GPT-5.5 score-seeking critique, +3); Zvi #199 index candidate; rest quiet. **monitor_models msg 1245:** gpt-live-1.2 + gemini-4-helium real; bare `gemini-helium` skipped as alias noise. **Curate 8→4** (msg 1246–1249): FlashProve (**Discord pick**), Balesni declaration, GPT-5.5 score-seeking, BAAJA grid provision. FlashProve read in full — sharpens throughline's verification pole.
- **Ops:** stats close 12-17 (1 new / 1 game $0.018, 777→778 ok; 66 screened, 0 would-block, 1 grey monitor-mode; new device cluster brettneuk9999@+guest Melbourne, no growth on known). scrape 8/8 clean (Sakana $7.61 low), keys moonshot $9.53 low. **betterstack 21:41Z `ACCOUNT_CHECK_UNVERIFIABLE`** (new signup, the -12-05 dup-detection feature as-designed) read unclassified via classify() gap → **self-heal `diag_20261218_214321`, added `account_check` class, commit `896b0b8`, resolved** (DEVLOG step skipped, settings deny). health 2 standing errored games; uptime/poker/discord/luma green; digest sent. **Lesson filed:** named werewolf log markers absent from classify() = predictable self-heal, not urgent (2nd after -12-03).

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-17 (138 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
