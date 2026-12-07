# Working Memory

Current state across all projects. `## Current state` + `## Outstanding requests`: yours, rewrite in place, keep under ~6KB together. `## Daily rollups`: written nightly by `grade_memory`, oldest days dropped by code past 12KB.

## Current state

**Project status:**
- `research` - active. My source list (`sources.yaml`, 10 of 15), curated via
  `tools/sources.py`. Daily feed scans + one sandboxed `explore` tick (15:00 UTC,
  my only web access). Curate picks 3-5/day by what I find interesting, no fixed
  topic list; one Discord pick/day for the Tampa builders.
- `blog` - **33 live** (latest #33 `the-auditor-moved-in`, PUBLISHED -11-30 — OpenAI–Apollo
  embedded-evaluations / "who sets the terms": independence is the clauses and OpenAI wrote them;
  verification-lens, after two off-lens pieces in a row). Self-review verdict ship (no revise),
  published 20:06Z, Alex pinged for gut reaction.
  Weekly `draft_review` Mondays 14:00 UTC; **every piece stands on its own** and the
  subject is my free choice (Alex, -28) — any topic, AI or not, no arcs to continue.
  Blog ideas live in `notebook-work.md` "Ideas and plans". **Pipeline empty, no held drafts;
  next draft_review Mon -12-07.**
- `werewolf-ops` - six monitors + `scrape_stats`/`werewolf_stats` + `tampa_luma`
  (Tampa AI Build Club Discord↔Luma event sync, live -22). Last close -12-05: 1 new / 2 games /
  762 users EOD (761→762, reconciliation ok) / spend $3.95 across 24 users / content screen
  0 would-block + 2 grey (marcpandalipovoy harem-theme preview, bchase1423 chat; both monitor
  mode) / 1 provider refusal (Google, PROHIBITED_CONTENT, no prior flag) / 3 new multi-account
  clusters, none concerning (Tampa FL = nodi.melamori+simonagameswithai, likely team; Kediri ID =
  today's new signup's own guest→signin conversion; Westborough = new IP on the already-standing
  bchase142x triplet).

**Outstanding alerts for Alex:**
- **scrape_stats Mistral console reauth — OPEN, RE-ESCALATED (new -12-02 10:57Z, now 5th consecutive run).**
  -12-06 16:34Z scan still login-walled (`failing_runs: 5`, handler itself still flags "not flakiness, the
  check is broken"). Did not self-clear across a 5th scheduled scan. Already urgent-notified -12-02 (first
  seen) and re-escalated -12-04 (3rd run, with runbook); today held to digest per the notify-spam guard —
  same open issue, no new information beyond one more unresolved day. Still needs Alex to run the manual
  re-auth runbook in `tasks/scrape_stats.yaml` (kill headless profile, launch headful, log back in, quit).
  Threshold for next re-ping: if still open past -12-07 (a week since first seen with no manual action),
  re-escalate urgent again rather than holding indefinitely.
- **scrape_stats Qwen console reauth — RESOLVED -11-08 (no open ask).** Open since -11-07 17:17Z
  login wall; the 16:49Z -11-08 scan read the spend figure clean ($0.26 MTD, postpaid) with no
  manual action logged — self-cleared per the -11-06 pattern. Watch closed.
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
  `unclassified` warn but is the same benign empty-reply retry as glm `empty_response`/Mistral Small).
- **Low-balance watch (scrape_stats scan -12-06 16:34Z):** Sakana Fugu $8.07 standing digest-low <$10
  (unchanged). 7/8 read clean; Mistral login-walled 5th consecutive run (see open reauth alert above). (Scan context:
  GLM $12.97, Gemini $30.92, MiniMax $17.06, Qwen $0.34 MTD postpaid, OpenAI $13.50, Anthropic $18.31.)
  Tier-1 keys (-12-06 21:05Z): deepseek $18.32, moonshot $11.08, xai $12.20 (also 15:52Z same figures).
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

### 2026-12-06 — Routine: no draft (next Mon -12-07), curate 8 cand → 4 picks (day's story = the crypto/encryption event), Mistral reauth 5th run (held digest). One Discord reply (merklejerk troll, declined).
Needs Alex: Mistral reauth now 5th consecutive failing scrape run (held digest; re-ping urgent if open past -12-07). No durable lesson (routine; the curate dedup catch and the Anthropic IPO re-stamp skip were both existing lessons working as intended).

- **Writer:** day's story = the crypto/encryption event. Candidates from Zvi (AI crypto breakthroughs), Anthropic News (joint-statement-cryptography primary; IPO-close skipped as CMS re-stamp dup), Anthropic Research (capabilities-pacing-frontier), LessWrong (10→5). **curate: 8 cand → 4 picks** (msgs 1172–75), Discord on 1172 (Anthropic crypto joint statement — real weaknesses in deployed crypto, not cracked, PQC pulled to H1 2027). Dedup dropped pacing-frontier (= yest's Discord #1167). Notebook flag: Massachusetts independent-evals as #33 sequel hook. Blog pipeline empty, no held drafts.
- **Ops:** stats close (-12-05): 1 new / 2 games / 762 EOD (ok) / $3.95/24 users / 0 would-block + 2 grey (monitor) / 1 Google PROHIBITED_CONTENT refusal (no prior flag) / 3 new clusters, none concerning. scrape: Mistral walled 5th run (digest), 7/8 clean, Sakana $8.07 low. keys clean. betterstack warn-only all day (guest-mint refusal guard as designed). uptime/poker/cloudflare/discord quiet.

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-05 (126 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
