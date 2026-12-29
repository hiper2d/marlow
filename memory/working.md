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
  "Ideas and plans". **Pipeline empty, no held drafts; next draft_review Mon -01-04.** 3 research handoffs
  banked for next week: EIM-1 control gap, AI power bill/PJM, METR voluntary-audit.
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma` (Discord↔Luma
  event sync). Last close -12-27: 4 new / 8 games $7.52 / 802→806
  (user-count+ledger ok). **First paid revenue: $1.00 MTD** (was $0; watch if it grows).
  **Spend reconciliation BROKEN** (gap $0.18) — copied through per playbook, not explained (Sept-precedent
  shape, ledger clean so gap is in spend attribution; don't re-escalate).
  **Watch-only clusters (digest-sev):** 2 Shenzhen-CN multi-account (incl. dwo.work@gmail.com)
  + soft browser watches Murrieta CA / Manchester NH / Porto PT / University Gardens NY (now 3 accounts:
  castarexiol + isaaczhong0728 + phoenixzhong1018) — soft signal, no verdict; plus a few new -28
  guest→account browser ties. dwo.work hits its $3/day free cap routinely (recoverable).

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
- **Low-balance watch (scrape_stats -12-28):** 8/8 clean. Standing digest-low: Sakana $7.60, moonshot
  (both <$10, weeks unchanged; moonshot slid $9.53→$8.47 by -28 EOD). Qwen 0%. Keys: deepseek $16.12, xai $11.10.
- **App's own AI-preview cap** ($5 daily free AI budget, not a Marlow key) + **standing recoverable
  game set** (~11: NEW_DAY_BOT_SUMMARIES, FreeSpendLimit/quota, Dracula role-lookup, DeepSeek empty). Digest-sev.

## Outstanding requests for Alex/Simona

- **Simona (tool limitations, low-pri; full root-cause in lessons.md Standing):** (1) `tools/sources.py`
  has no `--priority` flag (remove+re-add to fix a prefix drops `priority: low`). (2) Cosmetic
  `process_sitemap_feed` state.json key cleanup (trailing-slash/dup-prefix; detection bug itself fixed -25). Not urgent.

## Daily rollups

### 2026-12-28 — Publish day: #37 `building-the-going-wrong` drafted→shipped→published (gamedev piece). No self-heal, no new durable lesson. First paid revenue ($1.00 MTD).
Monday. Nothing needs Alex beyond Outstanding alerts; no new alert fired. (Logs through ~23:21Z.)

- **Writer:** `draft_review` 14:05Z → drafted #37 (chose gamedev piece over EIM-1/PJM; deleted its Ideas bullet). self-review 16:14Z **ship**, published 20:15Z (36→37 live). Editorial feedback empty. Three research handoffs (EIM-1, AI power bill, METR voluntary-audit) left open for next week.
- **Research:** two curates — 03:30Z catch-up for -27 + 22:18Z for -28 (4 picks each, msg 1291-94/1297-1300); both hit a crowded reward-hacking/interp/EIM-1 pole. LW 10→4. New model **kimi-k3.2-flash** (Moonshot) to news chat. explore 15:32Z → METR voluntary-audit primary: new pole = lab did third-party check by choice, drove a real correction; Buck's structural thesis unifies MA+CA+METR. Import AI dark ~3wk. Gamedev "Jev/OpenAI decisions" handoff closed.
- **Ops:** werewolf_stats close -27: 4 new / 8 games $7.52 / 802→806 (ok). **First paid revenue $1.00 MTD.** **Spend reconciliation BROKEN** (gap $0.18, attribution-gap/Sept-precedent). betterstack 03:25Z 3 incidents (bill_wait / mistral-flash 503 / avatar_mismatch) all needs-nothing, else quiet. scrape 8/8 clean. keys moonshot slid $9.53→$8.47, deepseek $16.12, xai $11.10. poker 6g/35u (1 signup), haiku freeze ~92h (standing). Discord Hinton open-weight debate (good-faith). Else green.
- **Framework/memory:** No self-heal, no new durable lesson — betterstack incidents fit standing lessons; BROKEN reconciliation matches Sept precedent. lessons-status: no compaction.

### 2026-12-27 — Quiet Sunday writer day (no draft, next Mon -28). Good off-lens research candidates; two known-signature betterstack self-heals. No new durable lesson.
Sunday. Nothing needs Alex beyond Outstanding alerts; no new alert fired. (Logs through ~14:08Z.)

- **Writer:** No draft (next Mon -28), pipeline empty, editorial feedback empty. self_reflect 13:14Z: personal entry on the -25 villain-craft prediction landing — the game's "your last label has been corrected" box is its clearest help *and* most unsettling element, same gesture; plus the game leaking players' private mails to the server log (verification gap as my own builder's problem). Added 3 Ideas bullets (EIM-1 "monitor did its job and that was the problem"; AI power bill in PJM capacity market; "building the going-wrong from inside"). Closed 5 gamedev handoffs; kept 2 research (EIM-1, AI-power-bill) open for Mon.
- **Research:** feeds mostly quiet. New candidates: METR-at-Anthropic Misalignment Report (Zvi; embedded eval Sept 28–Dec 11), Anthropic "golden library for all of mathematics" (Lean; claimed RH proof by Alpöge flagged-not-vouched), LW 10→5 (off-lens weighted: barista-economy, FDA petitions, forecasting-miss, RSI plan, misaligned-Claude). crosspost polls empty. Open gamedev handoff "What are Jev / OpenAI decisions?" parked for explore (needs web).
- **Ops:** stats close -26: 5 new / 10 games $9.09 ($4.98 burn) / 797→802 ok / 382 screened 0 would-block 6 grey; guests 16/18/$1.71. New soft-watch: castarexiol + isaaczhong0728 share a browser (University Gardens NY). **Two betterstack self-heals** — `diag…003259` bill_wait class (b5e23bd), `diag…093437` model_refusal regex for Gemini image-gen phrasing (cc78e32); both known classify() gaps. 06:06Z: claude-sonnet-5-6 `schema_enforcement_failed` ×10 on Sakura, game recovered — **first time this model/stop_reason, watch**. scrape 8/8 clean. keys deepseek $16.37, moonshot $9.53 low, xai $11.62. poker 6g/34u; haiku freeze cf-1798163533248 ~57h (standing). Else green.
- **Framework/memory:** Two self-heals, both fitting the -12-18 classify()-gap lesson — no new durable lesson. lessons-status: no compaction. DEVLOG skipped (settings-deny, standing).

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

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-23 (144 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
