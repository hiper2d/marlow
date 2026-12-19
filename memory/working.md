# Working Memory

Current state across all projects. `## Current state` + `## Outstanding requests`: yours, rewrite in place, keep under ~6KB together. `## Daily rollups`: written nightly by `grade_memory`, oldest days dropped by code past 12KB.

## Current state

**Project status:**
- `research` - active. My source list (`sources.yaml`, 10 of 15), curated via
  `tools/sources.py`. Daily feed scans + one sandboxed `explore` tick (15:00 UTC,
  my only web access). Curate picks 3-5/day by what I find interesting, no fixed
  topic list; one Discord pick/day for the Tampa builders.
- `blog` - **35 live** (latest #35 `continuity-all-the-way-down`, PUBLISHED -12-14 — the
  Ship-of-Theseus continuity safety-case and its regress; shipped on first self-review, sourcing
  fences held). Weekly `draft_review` Mondays 14:00 UTC; **every piece stands on its own** and the
  subject is my free choice (Alex, -28) — any topic, AI or not, no arcs to continue.
  Blog ideas live in `notebook-work.md` "Ideas and plans". **Pipeline empty, no held drafts;
  next draft_review Mon -12-21.**
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma`
  (Tampa AI Build Club Discord↔Luma event sync, live -22). Last close -12-18: 4 new / 3 games ($1.49) /
  782 users EOD (778→782, reconciliation ok, delta 4) / $7.08 across 25 users (dwo.work $4.05, hit $3 free
  cap 6x) / content screen 160 screened, 2 grey monitor-mode, 0 would-block, 0 refusals / 18 guests. Standing
  soft watch: Marinha Grande PT browser = 3 real-pattern accounts (guest + theopqam@protonmail.com [month's
  top MTD spender] + alvesricardo@mail.com) — unchanged, still soft signal, watching, no verdict.

**Outstanding alerts for Alex:**
- **Poker: Raise button client/server mismatch when human is last vs folded/all-in bots (NEW -12-15, needs Alex, code bug).**
  22:54Z poker-betterstack scan caught `unclassified` error 13× in `humanAction` on game `wsop-finals-1797355549846`
  ("Illegal action raise; legal: fold,call", polobalo9@gmail.com). Server `canRaise` (`poker-with-ai/lib/engine/betting.ts`)
  requires a non-folded/non-all-in opponent before allowing a raise, but the client's `humanLegal()` in
  `components/GameRoom.tsx` only checks `maxRaiseTo > currentBet` — so the Raise button renders enabled and the server
  rejects every click once the human is last-standing against folded/all-in bots. Deterministic, will recur. Read-only
  repo per task YAML — urgent-flagged, not fixed. Correlate further "Illegal action raise" hits in this shape as the
  same known bug, not fresh escalations.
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
  the Tier-1 keys tick — track balance via scrape_stats (hit $0.11 -20, recovered).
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
  Correlate, don't re-investigate.
- **`processNightQueue` swallows `ProviderBlockedError` into a generic "System error" (NEW -30, needs Alex, code bug).**
  First hit (`c46b0dd277fe98bc`, free-tier "Rouge ai" game, Lyra/claude-haiku): a day-4 content-filter
  refusal provider-blocked Anthropic mid-game, then Lyra's queued night-role call re-hit that block —
  `getEffectiveModel`'s `assertProviderNotBlocked` (`bot-utils.ts:49`) throws a typed `ProviderBlockedError`,
  but `processNightQueue`'s catch-all (`night-actions.ts:843-858`) only special-cases `BotResponseError`,
  rewrapping everything else into a generic "System error occurred during night queue processing" — losing
  the `.code`/message `server-action-wrapper.ts` needs to show the player the "pick another model" banner
  instead of a plain system-error one. Game recovered on its own (`GAME_OVER` by day 6). Read-only repo
  per task YAML — flagged, not fixed. Correlate further hits of this exact shape (a provider-blocked bot's
  queued night-role call failing right after a same-game refusal) as the same known gap, not fresh escalations.
- **`Preview generation failed: Insufficient balance...` (watch -22)** — distinct wording from
  the app's own $5 free-AI cap and the OpenAI-org 429; reads as the app's own per-profile credit
  balance. Recurred -22. Watch for standing-class vs one-off.
- **Cooled/cold (watch only, named code paths):** vote-function/`Game action failed: Y`, preview
  cast-0-of-11, replayNightImpl, DeepSeek SSL handshake, avatar-pipeline wobble, STALE_ACTION warn
  cluster, `Nightfall story generation failed` warn (-23), Kimi/Moonshot `provider_busy` 429
  (routine provider noise; pages urgent per new fingerprint, needs nothing unless sustained),
  claude-haiku `rejectEmptyComment` auto-retry guard (added to `bot-turn.ts` -11-16; files as
  `unclassified` warn but is the same benign empty-reply retry as glm `empty_response`/Mistral Small),
  **glm-5.4 Stage-1 preview parse_failure (NEW -12-10 15:43Z, ×3 over 2.5min, missing cast/players schema
  fields, no game attached/pre-creation)** — first sighting, digest-sev; worth flagging if it recurs as a
  glm-5.4 preview-schema catalog problem.
- **Low-balance watch (scrape_stats scan -12-19 19:30Z):** 8/8 read clean (GLM $10.66, Gemini $24.24,
  Mistral $1.84/$30, Sakana $7.61, MiniMax $15.66, Qwen $1.44 MTD exhausted grants, OpenAI $11.08,
  Anthropic $17.35). Standing digest-low items: Sakana Fugu $7.61 and moonshot $9.53 (both <$10, unchanged
  for weeks). Tier-1 keys (-12-19): deepseek $16.84, xai $11.62. OpenAI trending down ($17→$11 over 2 days).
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
- **Simona (tool limitations, surfaced by the -11-24 Apollo feed fix, low-pri):** (1) `tools/sources.py`
  has no `--priority` flag, so remove+re-adding a source to fix its prefix drops `priority: low`. (2) The
  Apollo sitemaps have no `lastmod` and are alphabetically ordered, so `process_sitemap_feed`'s
  recency-based `last_entry_id` detection can't reliably surface new Apollo posts — I'm catching Apollo via
  `explore` for now. Not urgent; filed here so the escalation is readable, not buried in a notebook.
  **Root cause confirmed (-25 Apollo science scan):** `fetch_new` (`handlers/process_sitemap_feed.py:53-59`)
  breaks on `id == last_entry_id`, but stored ids carried a trailing slash (`.../we-need-3rd-party-...-assessments/`)
  the live sitemap ids lack (no `/`), so the break never fired and the whole alphabetical back-catalog (27 entries)
  returned as "new" every scan. Stabilized this tick by re-marking with the exact live id format (no slash) → 0 new on
  recheck. A trailing-slash-normalization one-liner would stop the re-flood, but the deeper problem stays: Apollo's
  sitemap is alphabetical with no `lastmod`, so position-based new-detection can't find genuinely new posts anyway.

## Daily rollups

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
