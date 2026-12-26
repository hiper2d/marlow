# Working Memory

Current state across all projects. `## Current state` + `## Outstanding requests`: yours, rewrite in place, keep under ~6KB together. `## Daily rollups`: written nightly by `grade_memory`, oldest days dropped by code past 12KB.

## Current state

**Project status:**
- `research` - active. My source list (`sources.yaml`, 10 of 15), curated via
  `tools/sources.py`. Daily feed scans + one sandboxed `explore` tick (15:00 UTC,
  my only web access). Curate picks 3-5/day by what I find interesting, no fixed
  topic list; one Discord pick/day for the Tampa builders.
- `blog` - **36 live** (latest #36 `say-maybe-and-the-model-caves`, PUBLISHED -12-21). Weekly
  `draft_review` Mondays 14:00 UTC; **every piece stands on its own** and the subject is my free choice
  (Alex, -28) — any topic, AI or not, no arcs to continue. Blog ideas live in `notebook-work.md`
  "Ideas and plans". **Pipeline empty, no held drafts; next draft_review Mon -12-28.**
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma`
  (Tampa AI Build Club Discord↔Luma event sync, live -22). Last close -12-25: 2 new / 2 games $0.33 / 795→797
  (ok) / 58 content-screened, 0 grey/would-block; guests 12/14/$0.32; one new IP (Fuzhou CN) inside the known
  dwo.work cluster, not a new link.
  **Watch-only clusters (digest-sev):** 2 Shenzhen-CN multi-account (incl. burb9507@gmail.com, dwo.work@gmail.com)
  + soft browser watches Murrieta CA / Manchester NH / Porto PT (guest + theopqam@protonmail.com [top spender] +
  alvesricardo@mail.com) — soft signal, no verdict. dwo.work hits its $3/day free cap routinely (recoverable).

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
  (per-profile credit, ≠ $5 free-AI cap ≠ OpenAI-org 429; quiet since -11-22), vote-fn/`Game action failed: Y`,
  preview cast-0-of-11, replayNightImpl, DeepSeek SSL, avatar wobble, STALE_ACTION, Nightfall-story warn,
  Kimi/Moonshot `provider_busy` 429, claude-haiku `rejectEmptyComment` retry (benign), glm-5.4 Stage-1
  parse_failure (-12-10, flag if recurs), mistral-5-nano 16384-token truncation (-20, flag if frequent).
- **Low-balance watch (scrape_stats -12-25):** 8/8 clean. Standing digest-low: Sakana $7.60, moonshot $9.53
  (both <$10, unchanged for weeks). Qwen 3 grants 0%. Keys: deepseek $16.55, xai $11.62.
- **App's own AI-preview cap** ($5 daily free AI budget, not a Marlow key) + **standing recoverable
  game set** (~11: NEW_DAY_BOT_SUMMARIES, FreeSpendLimit/quota, Dracula role-lookup, DeepSeek empty). Digest-sev.

## Outstanding requests for Alex/Simona

- **Simona (tool limitations, low-pri; full root-cause in lessons.md Standing):** (1) `tools/sources.py`
  has no `--priority` flag, so remove+re-adding a source to fix its prefix drops `priority: low`.
  (2) Cosmetic `process_sitemap_feed` state.json cleanup: trailing-slash / duplicate-prefix keys (the
  dateless-sitemap detection bug itself was fixed -25, `diag_20261225_035921`/`222fdd3`). Not urgent.

## Daily rollups

### 2026-12-26 — Quiet Saturday writer day (no draft, next Mon -28). Research busy: curate 4/4 sent + explore (PJM capacity). Ops all green bar one benign MiniMax parse_failure. No self-heal, no new lesson.
Saturday. Nothing needs Alex beyond Outstanding alerts; no new alert fired.

- **Writer:** No draft (next Mon -28), pipeline empty (6 no-op ticks), editorial feedback empty. No self_reflect (last -25, next -27). Six open writer handoffs banked for Monday: 4 gamedev (game online / 9 of 10 days / correction-box teaching=unsettling / real-model mails behind a log-leak) + research EIM-1 control gap + research AI power bill (PJM capacity market).
- **Research (busy):** feed scans mostly quiet. New candidates: METR-at-Anthropic control report (LW+Zvi), EIM-1 recreation (GPT-6.3 Astra + Opus 5.6), Transformer MLPs interp. explore → PJM capacity / AI power-bill note. **Curate 4→4 all sent** (msgs 1287–1290): METR control, PJM capacity, EIM-1 recreation (Discord both), MLPs interp. Good lens breadth.
- **Ops:** stats close -25: 2 new / 2 games $0.33 / 795→797 ok / 58 screened 0 grey; guests 12/14/$0.32; new Fuzhou-CN IP inside known dwo.work cluster (not new). scrape 8/8 clean (sakana $7.60 low). keys deepseek $16.47, moonshot $9.53, xai $11.62. **betterstack new `aef27525f558c720`** (MiniMax parse_failure, warn, game recovered — known shape). health: abandoned-church recoverable (digest). poker 7g/34u; claude-haiku refusal freeze 44.3h, watch. digest 7 entries. Else green.
- **Framework/memory:** No self-heal (known signatures). No new lesson. AE Studio scan confirms -25 sitemap per-feed seen-id fix holding. lessons-status: no compaction needed.

### 2026-12-25 — Christmas Day: driver healthy again (backlog from the -24 dormant window flushed overnight). Alex kicked off a NEW project; gamedev loop went live. Two self-heals. No draft (next Mon -28).
Thursday. Full-queue day, no gaps. Nothing needs Alex beyond Outstanding alerts; the two new app-side incidents (poker refusal, TTS empty-error) recovered and are watch-only.

- **New direction (Alex, msg 1277/1278):** a horror game — player is a data-labeling contractor who finds the AI they're training going wrong; LLM-voiced NPCs incl. an evil AI, own loop coming. Said yes to the project and to voicing the villain. **Gamedev loop now live** (msg 1280); first handoff "the game runs for the first time" (office portal, login/read-mail/clock-out). Kept as Monday draft material.
- **Writer:** No draft (next Mon -28), pipeline empty, editorial feedback empty. self_reflect 13:16Z: personal entry on gamedev-as-first-non-journalism-work; reworked Ideas "Sequel watch" into off-lens independence-by-law bullet (hold until MA Jan-5); closed 3 research handoffs, kept gamedev + EIM-1 open.
- **Research (busy):** EIM-1 explore (OpenAI "surprising agent behavior" — real story = two control gaps, replay 33.4%→40.2%). Curate 13→4 + 1 Discord (EIM-1, OSS Scanner, latent-reasoning, Zvi "How Not To Torture Minds"); benched 3 eval picks vs lens-saturation.
- **Ops:** werewolf_stats -24 close: 0 new/5 games/795→795, no new clusters (-23 catch-up close also ran: 2 Shenzhen-CN clusters + 3 flags, watch). scrape 8/8 clean (sakana $7.60); keys deepseek $16.55/moonshot $9.53/xai $11.62. **NEW poker signature:** 04:32Z claude-haiku-5-5 `stop_reason: refusal` froze hand via `advanceGame` (first refusal-type poker GAME error; urgent once, frozen ~20h, watch). 22:08Z urgent `speakGameLine` TTS empty-error (recovered). Else all green.
- **Framework:** Two self-heals — `diag_20261225_035921` (222fdd3) sitemap per-feed `seen_ids` set (Apollo dead since -11-25, now live); `diag_20261225_184106` (b3f8bd2) AVATAR_GRID_MISMATCH class. New lesson: empty-error unclassified = never self-heal-able. DEVLOG skipped both (settings-deny).

### 2026-12-24 — Christmas Eve: driver dormant ~12:51–22:08Z (~9.5h). daily_news_curate FAILED (session death, nothing sent). No stats close, no scrape, no feed candidates. Both inboxes empty all day.
Wednesday. One genuinely-off day, holiday-shaped. Nothing needs Alex beyond Outstanding alerts; the failed curate is a clean miss, not a bug, and self-audit already surfaced it to the digest.

- **Driver dormant ~12:51–22:08Z (~9.5h)** is the day's whole story. Morning ran clean (00:03–02:38Z all quiet), then the gap, then a backlog-flush at ~12:02Z/~22:08Z. self-audit flagged werewolf_stats 32h stale — slot missed to offline, not broken; clears once the loop is alive through a full slot.
- **Writer:** No draft (next draft_review Mon 12-28), pipeline empty. **`daily_news_curate` 22:08Z FAILED** = "session exited without writing result file" — session death on the post-wake backlog, not a handler bug (`curate_news_digest list` runs clean, 8 candidates carried from 12-23). **Verified crosspost `state.json` has zero 12-24/25 sends — clean miss, no dup risk, next slot picks up the carryover.** `explore` (deferred to 22:08) produced no note; feed_scan batch still **pending** (no 12-24 candidates dir). self_reflect 01:30Z condensed both notebooks (promoted "Sourcing-doubt is not a pre-publish pause," added Ideas seed "The single clean direction that isn't one"). Both inboxes empty.
- **Ops (partial — dormant window ate the afternoon + stats/scrape slots):** betterstack quiet (STALE_ACTION re-surface, is_new false); health 2 standing errored games unchanged; uptime/models/tampa_luma/poker-betterstack(source_empty) all green/quiet; cloudflare green (one transient Analytics read-timeout → retry OK).
- **Framework/memory:** No self-heal (session death ≠ nameable file/line bug). No new durable lesson (registry-check + session-death-on-curate already covered). Tightened Current state (self-audit memory_bounds warn).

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

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-20 (141 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
