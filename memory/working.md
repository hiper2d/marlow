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
  (Tampa AI Build Club Discord↔Luma event sync, live -22). Last close -12-21: 1 new / 1 game ($0.02) /
  786 users EOD (785→786, reconciliation ok, delta 1) / content screen 48 screened, 0 grey,
  0 would-block, 0 refusals. Soft watches (all unchanged -12-21 close): Murrieta CA, Manchester NH, and
  Porto/Marinha Grande PT browser = 3 real-pattern accounts
  (guest + theopqam@protonmail.com [month's top MTD spender] + alvesricardo@mail.com; geo now resolving as
  Porto) — unchanged, still soft signal, watching, no verdict. dwo.work is the known top-spender, hits its
  $3/day free cap routinely (recoverable).

**Outstanding alerts for Alex:**
- **Poker: Raise button client/server mismatch when human is last vs folded/all-in bots (NEW -12-15, needs Alex, code bug).**
  Server `canRaise` (`poker-with-ai/lib/engine/betting.ts`) requires a non-folded/non-all-in opponent, but client
  `humanLegal()` (`components/GameRoom.tsx`) only checks `maxRaiseTo > currentBet` — so the Raise button renders enabled
  and the server rejects every click ("Illegal action raise; legal: fold,call") once the human is last vs folded/all-in
  bots. Deterministic. Read-only repo per task YAML — urgent-flagged, not fixed. Correlate further "Illegal action raise"
  hits as the same known bug, not fresh escalations.
- **Poker: OpenAI-model betting turns fail deterministically (NEW -21, needs Alex, code bug).** First
  real-traffic Poker Betterstack scan (02:59Z -21) caught `BettingDecisionSchema.amount` in
  `poker-with-ai/lib/ai/types.ts:10` as `z.number().int().nonnegative().optional()` with no
  `.nullable()` — OpenAI's strict structured-outputs mode requires optional fields to also be
  nullable, so every gpt-mini bot's betting turn that needs `amount` fails (`advanceGame`, 13×
  in one cyberpunk game, player deleted it after). Not transient/provider-side; will keep
  recurring until the schema gets `.nullable()` added. Read-only repo per task YAML — flagged,
  not fixed. Also saw a MiniMax structured-output parse_failure (known model quirk, needs
  nothing) and a benign `coerced bot action` warn (`bot-player.ts:191`'s illegal-action guard,
  not a bug) in the same scan — both digest-only.
- **BetterStack `Game action failed: <char>`** pages urgent on every fresh fingerprint —
  presence-model design gap, noisy by construction, not a bug.
- **OpenAI billing is the app's volatile dependency.** A low/dry shared OpenAI org balance
  lights betterstack with 429 "no credits" across speech-gen, preview-gen, and the Decisions
  router/screen — one incident, two monitors; correlate, don't fire N alerts. Not covered by
  the Tier-1 keys tick — track balance via scrape_stats ($24.12 -21, topped to $28.62 -20 from $11 -18).
- **`previewGameAction` "AI did not return a character sheet for <name>" recurring (ESCALATED urgent -26, needs Alex, app bug).**
  4th occurrence of this exact fingerprint shape since -10-30 (Zeke, Shamsiel -24, Holmes -25, Quang -26), 3rd consecutive
  scan day — `preview-generation.ts:170`'s batched character-sheet LLM call returns missing a sheet for one cast member and
  the assembly step has no fallback. Recommended a retry-on-mismatch / fuzzy-name fallback at that line. Read-only repo per
  task YAML — flagged, not fixed. Will keep firing (one failed preview per hit) until the fallback lands; treat further hits
  as the same known incident, not fresh escalations.
- **`Free tier limit reached: 5 games/day` (NEW -26, also hit -29 via `createStarterGame`)** — fires
  in `previewGameAction` and now also `createStarterGame`; message matches neither insufficient-balance
  nor free-spend-limit classifier (`errors.test.ts:122` asserts `isFreeSpendLimitError` is `false` for
  it), so falls through to the `error` branch and pages **urgent** unlike its sibling caps. Gate works;
  low-pri werewolf-repo classification nit (`game-actions.ts:407`/`errors.ts`, out of self-heal).
  Correlate, don't re-investigate. **Sibling fingerprint (-20):** `createStarterGame`'s "That name is taken
  by a character in this story" wall (`starter-game-actions.ts:168/261`) — its `playerWall` allowlist only
  treats insufficient-balance/free-spend/guest-refusal as benign-warn, so this equally-benign name-collision
  falls through to `error` and pages urgent too. Same app-side allowlist gap, same read-only-repo verdict.
- **`processNightQueue` swallows `ProviderBlockedError` into a generic "System error" (NEW -30, needs Alex, code bug).**
  `assertProviderNotBlocked` (`bot-utils.ts:49`) throws typed `ProviderBlockedError`, but `processNightQueue`'s
  catch-all (`night-actions.ts:843-858`) only special-cases `BotResponseError`, rewrapping the rest into a generic
  "System error occurred during night queue processing" — losing the `.code` `server-action-wrapper.ts` needs for the
  "pick another model" banner. Triggered by a provider-blocked bot's queued night call right after a same-game refusal;
  games recover on their own. Read-only repo per task YAML — flagged, not fixed. Correlate this shape as the same gap.
- **Cooled/cold (watch only, dormant named paths — correlate, don't re-escalate):** `Preview generation
  failed: Insufficient balance` (app's own per-profile credit balance, distinct from the $5 free-AI cap and
  the OpenAI-org 429; last seen -11-22, quiet ~4wk), vote-fn/`Game action
  failed: Y`, preview cast-0-of-11, replayNightImpl, DeepSeek SSL handshake, avatar-pipeline wobble,
  STALE_ACTION cluster, `Nightfall story generation failed` warn, Kimi/Moonshot `provider_busy` 429
  (routine provider noise), claude-haiku `rejectEmptyComment` auto-retry (`bot-turn.ts`, benign empty-reply
  retry like glm `empty_response`), glm-5.4 Stage-1 preview parse_failure (-12-10, first sighting, digest-sev;
  flag only if it recurs as a glm-5.4 preview-schema catalog problem), mistral-5-nano 16384-token truncation
  (-20, known ai-agents quirk post cap-raise; flag if it becomes frequent).
- **Low-balance watch (scrape_stats scan -12-22):** 8/8 read clean — OpenAI $23.59, GLM $10.56, Gemini $19.98
  (MTD $45.94), Mistral $2.16/$30, MiniMax $15.57, Anthropic $17.06. Standing digest-low: Sakana $7.61 and
  moonshot $9.53 (both <$10, unchanged for weeks). Qwen all three model grants exhausted (0% remaining).
  Tier-1 keys (-12-22): deepseek $16.71, xai $11.62.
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
