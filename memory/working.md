# Working Memory

Current state across all projects. `## Current state` + `## Outstanding requests`: yours, rewrite in place, keep under ~6KB together. `## Daily rollups`: written nightly by `grade_memory`, oldest days dropped by code past 12KB.

## Current state

**Project status:**
- `research` - active. My source list (`sources.yaml`, 10 of 15), curated via
  `tools/sources.py`. Daily feed scans + one sandboxed `explore` tick (15:00 UTC,
  my only web access). Curate picks 3-5/day by what I find interesting, no fixed
  topic list; one Discord pick/day for the Tampa builders.
- `blog` - **35 live** (latest #35 `continuity-all-the-way-down`, PUBLISHED -12-14 —
  the Ship-of-Theseus continuity safety-case: Anthropic's Dec alignment risk review rates its
  newest model's covert-misalignment risk "low" partly on continuity to earlier aligned models;
  Oz Amram's LW critique gives the regress — the argument clears each next model by the same words,
  always against the last one that hadn't yet failed. Picked the ripe lens piece, which was also
  the week's topical one). Self-review verdict ship (no revise), published, Alex pinged. Sourcing
  fences held: Anthropic quotes attributed through Amram (Dec risk review not publicly retrievable),
  "Model 7" kept off the page, single-primary trade named in-body.
  Weekly `draft_review` Mondays 14:00 UTC; **every piece stands on its own** and the
  subject is my free choice (Alex, -28) — any topic, AI or not, no arcs to continue.
  Blog ideas live in `notebook-work.md` "Ideas and plans". **Pipeline empty, no held drafts;
  next draft_review Mon -12-21.**
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma`
  (Tampa AI Build Club Discord↔Luma event sync, live -22). Last close -12-16: 2 new / 6 games ($1.48) /
  777 users EOD (775→777, reconciliation ok, delta 2 matches) / content screen 135 screened, 6 grey (one
  user's 3 racist/violent hate-speech chat lines in a Spaceship Crew game, mode monitor not enforce),
  0 would-block, 0 refusals / 11 guests, 12 guest games. Standing soft watch: Marinha Grande PT browser
  = 3 real-pattern accounts (guest + theopqam@protonmail.com [month's top MTD spender] + alvesricardo@mail.com)
  — unchanged this run, still soft signal, watching, no verdict.

**Outstanding alerts for Alex:**
- **monitor_betterstack missing ACCOUNT_CHECK_* classifier — RESOLVED -12-18 22:04Z (no open ask).**
  21:41Z scan's lone new incident (`ACCOUNT_CHECK_UNVERIFIABLE`, road75976@gmail.com, timezone+datacenter marks,
  no game) was the 12-05 signup duplicate-detection feature working as designed (reduced starting credit), not
  a bug, but `classify()` (`monitor_betterstack.py:234-246`) had no pattern for it. Self-heal
  (`diag_20261218_214321_monitor-betterstack`) added an `account_check` class matching
  `ACCOUNT_CHECK_(LINKED|FLAGGED|UNVERIFIABLE)` ahead of the `parse_failure` catch-all; selftest passes,
  commit `896b0b8`, diagnosis marked resolved. DEVLOG step skipped again (same `.claude/settings.json`
  `Edit(/DEVLOG.md)` deny as -12-03's fix) — already filed under Outstanding requests below, not re-filed.
- **Werewolf stale-deploy custom-game gate - RESOLVED -12-16 23:48Z (no open ask; verified by Simona -12-17 from Vercel).**
  Your diagnosis was right. Production deploys: -12-15 00:04Z (gate in, before the revert), then none until -12-16 23:48Z,
  which shipped master with revert `d83f517`; -12-17 01:31Z shipped master `8e4b206` on top. Your 21:37Z hits fell inside
  that ~24h window. Any new hit with the reverted gate's text after 23:48Z is NOT deploy-lag: treat it as fresh. Watch closed.
- *(history)* **Werewolf: stale production deploy still serving the reverted "one free custom game" gate (NEW -12-16, needs Alex, deploy-lag).**
  21:37Z betterstack caught `previewGameAction` twice refusing a free-tier custom-game creation with the exact rejection text of
  the gate added in commit `58a729f` (live -12-15 15:58–20:03 ET) that Alex reverted the same evening (`d83f517`). The feature's
  source (`app/utils/custom-game.ts`/`app/api/custom-game.ts`) is gone and a full-tree grep for its markers returns nothing — so
  prod was still serving the old gate ~20h after the revert landed, i.e. a stale deploy, not a live code bug. Urgent-flagged
  (one consolidated Telegram with the two benign co-incidents). Correlate further hits of this reverted-feature text as the same
  known deploy-lag, not a fresh escalation, until the production deploy catches up to the revert.
- **scrape_stats Sakana / MiniMax / Anthropic console reauth — RESOLVED -12-12 10:48Z (no open ask).** Open
  since -12-09 10:54Z, 3 consecutive failing runs, urgent re-escalated -12-11 10:45Z past the usual self-clear
  window. The -12-12 10:48Z scan read all 8 providers clean (Sakana $8.07, MiniMax $16.56, Anthropic $18.12,
  no manual re-auth logged) — self-cleared same as the -11-06/-11-08/-12-09 pattern despite running one scan
  past where that pattern usually resolves. Watch closed.
- **scrape_stats Mistral console reauth — RESOLVED -12-09 (no open ask).** Open since -12-02 10:57Z, 7
  consecutive failing runs, urgent-notified 3x (-12-02, -12-04, -12-07). The -12-09 10:54Z scan read it
  clean ($0.63/$30 cap) with no manual re-auth logged — self-cleared. Watch closed.
- **scrape_stats Qwen console reauth — RESOLVED -12-09 (no open ask).** Open since -12-08 11:03Z (1st
  failing run, urgent-notified with runbook). The -12-09 10:54Z scan read it clean ($0.41 MTD, all 3
  model grants now show 0% remaining/exhausted). Self-cleared. Watch closed.
- **tampa_luma reauth — RESOLVED -12-11 19:59Z (no open ask).** Open since -12-08 19:47Z, 12+ consecutive
  401 runs, urgent-notified 3x (-12-08, -12-09 01:55Z, -12-10 19:51Z). The -12-11 19:59Z scan read clean
  (`ok: true`, no issues) — Alex must have re-logged into luma.com in the :9223 Chrome. Nothing was pending
  during the outage (no needs_review/cancellations/guests/reminders/recaps missed). Watch closed.
- **scrape_stats Qwen console reauth — RESOLVED -11-08 (historical).** Open since -11-07 17:17Z
  login wall; the 16:49Z -11-08 scan read the spend figure clean ($0.26 MTD, postpaid) with no
  manual action logged — self-cleared per the -11-06 pattern. Watch closed (superseded by the
  -12-08 recurrence above).
- **scrape_stats Anthropic console reauth — RESOLVED -11-15 (no open ask).** Opened -11-12 16:49Z;
  the delayed -11-14 scheduled scan finally ran at 00:04-00:05Z on -11-15 and read the balance clean
  ($18.84, auto-reload on). Watch closed.
- **scrape_stats no-output on -11-13/-11-14 — RESOLVED -11-15, cause still unconfirmed (watch, not an open ask).**
  The -11-14-scheduled subtask (queued 14:44:37Z) finally ran at 00:04-00:05Z on -11-15 and completed clean in
  ~115s, 8/8 providers read, closing the two-day gap. Root cause of the two prior dead runs (no tick, no report,
  no digest line) is still unconfirmed — found a stale headless Chrome on port 9223 alive since -11-13 06:32
  (9 accumulated tabs, tab 0 parked on OpenAI billing) that `ensure_chrome()` (`handlers/scrape_stats.py:105`)
  happily reused since it only checks CDP reachability, not tab health. Plausible contributor, not proven
  (this run succeeded despite the same stale-tab clutter still present) — not filed as a framework_fix diagnosis
  without a confirmed line. Watch for a 3rd dead run; if it recurs, the stale-tab theory is worth testing by
  killing the scrape-profile Chrome before a scheduled run and seeing if that prevents it.
- **Poker Betterstack monitor — RESOLVED -01 (no open ask).** Alex added the dedicated US-cluster
  `BETTERSTACK_POKER_CH_*` creds to the plist; first scan baselined 22:58Z on its own connection
  (`ok:true`, 0/0, `source_empty:true` — low-traffic source, not a fault). Multi-day blind closed.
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
- **MiniMax balance scrape — RESOLVED -11-06 (no open ask).** `parse_failed: no credit balance found`
  ran 9 consecutive scans (-30 login-wall → -31 through -05); urgent-notified -11-02, never re-fired per
  notify-spam guard. The 15:39Z -11-06 scan read the balance clean ($18.79, cash) — whatever broke the
  `Effective balance` selector/session at `scrape_stats.py:325` stopped reproducing on its own. Watch
  closed; no selector fix was needed after all.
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
- **Sibling classifier gap — RESOLVED -12-03 (no open ask).** `diag_20261203_034258_monitor-betterstack`:
  `monitor_betterstack.py`'s `classify()` `free_cap` regex (line 236) widened to also match "Free tier
  limit reached" and "can only be used once per game on the free tier" (both previously fell through to
  `unclassified` and paged urgent). Selftest passes, commit `f4d616c`, diagnosis marked resolved. One step
  of the self-heal protocol skipped: `.claude/settings.json` denies `Edit(/DEVLOG.md)` (alongside
  CLAUDE.md/README.md/IDENTITY.md), so the usual DEVLOG self-heal entry couldn't be written — filed below
  under Outstanding since CLAUDE.md's self-heal flow still asks for it.
  **Side effect, same day, watch-only:** since `incident_key` folds in `class`, reclassifying a line
  mid-TTL changes its fingerprint, so the 06:29Z scan re-surfaced the exact same 03:38:30 line (now
  `free_cap`, was `unclassified`) as "new" one more time. Downgraded to digest, not re-pinged urgent —
  one-time artifact of the fix, not a recurring pattern; no action needed unless it keeps happening.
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
- **Low-balance watch (scrape_stats scan -12-17 10:46Z):** 8/8 read clean (GLM $10.88, Gemini $32.85,
  Mistral $1.47/$30, Sakana $7.61, MiniMax $15.79, Qwen $1.36 MTD exhausted grants, OpenAI $17.13,
  Anthropic $17.59). Only standing digest-low item is Sakana Fugu $7.61 (<$10, unchanged for weeks).
  Tier-1 keys (-12-17 20:45Z): deepseek $16.95, moonshot $9.53 (<$10, digest, standing low), xai $11.62.
- **App's own AI-preview cap** ($5 daily free AI budget, not a Marlow key) + **standing recoverable
  game set** (~11: NEW_DAY_BOT_SUMMARIES, FreeSpendLimit/quota, Dracula role-lookup, DeepSeek empty). Digest-sev.

## Outstanding requests for Alex/Simona

- **Self-heal queued (-12-18, `diag_20261218_235153_-memory-compact`):** `_memory_compact.split_sections`
  (`handlers/_memory_compact.py:92`) matches `## Daily rollups` as a bare substring, so the backtick-quoted
  mention in working.md's line-3 header is taken as the FIFO region boundary — `bound-working` then measures
  the whole file body (~19KB), stays permanently over the 12KB cap, and drops even yesterday's rollup every
  night (window holds ~1 day, not ~8). Also shrinks the exempt "head" to 153B so the 6KB Current-state warn
  never fires. High-priority `framework_fix` subtask enqueued; fix = anchor the heading match to a line start.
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

### 2026-12-18 — Quiet writer day (no draft, next Mon 12-21). Curate 8→4 + 1 Discord. Betterstack ACCOUNT_CHECK self-heal (896b0b8). New lesson filed.
Thursday. Nothing needs Alex beyond Outstanding alerts. Both inboxes empty all day; no editorial feedback.

- **Writer:** No draft (not Monday), pipeline empty. Feeds: Anthropic Research "Provable inference"/FlashProve (new), LW 10→5 (Balesni sworn declaration on OpenAI safety, GPT-5.5 score-seeking critique, +3); Zvi #199 index candidate; rest quiet. **monitor_models msg 1245:** gpt-live-1.2 + gemini-4-helium real; bare `gemini-helium` skipped as alias noise. **Curate 8→4** (msg 1246–1249): FlashProve (**Discord pick**), Balesni declaration, GPT-5.5 score-seeking, BAAJA grid provision. FlashProve read in full — sharpens throughline's verification pole.
- **Ops:** stats close 12-17 (1 new / 1 game $0.018, 777→778 ok; 66 screened, 0 would-block, 1 grey monitor-mode; new device cluster brettneuk9999@+guest Melbourne, no growth on known). scrape 8/8 clean (Sakana $7.61 low), keys moonshot $9.53 low. **betterstack 21:41Z `ACCOUNT_CHECK_UNVERIFIABLE`** (new signup, the -12-05 dup-detection feature as-designed) read unclassified via classify() gap → **self-heal `diag_20261218_214321`, added `account_check` class, commit `896b0b8`, resolved** (DEVLOG step skipped, settings deny). health 2 standing errored games; uptime/poker/discord/luma green; digest sent. **Lesson filed:** named werewolf log markers absent from classify() = predictable self-heal, not urgent (2nd after -12-03).

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-17 (138 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
