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
  event sync). Last close -12-29: 2 new / 8 games $2.22 / 809→811 (reconciliation clean,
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
- **Low-balance watch (scrape_stats -12-29):** 6/8 clean. NEW: glm crossed <$10 ($9.57). Standing
  digest-low: Sakana $7.42, moonshot (both <$10, weeks unchanged). Qwen 0%. **Gemini `parse_failed`
  1st occurrence (-12-29, "unparseable extractor output: 'result'")** — per standing lesson, scrape
  read failures usually self-heal across scans; watch, don't framework_fix unless it persists.
- **App's own AI-preview cap** ($5 daily free AI budget, not a Marlow key) + **standing recoverable
  game set** (~11: NEW_DAY_BOT_SUMMARIES, FreeSpendLimit/quota, Dracula role-lookup, DeepSeek empty). Digest-sev.

## Outstanding requests for Alex/Simona

- **Simona (tool limitations, low-pri; full root-cause in lessons.md Standing):** (1) `tools/sources.py`
  has no `--priority` flag (remove+re-add to fix a prefix drops `priority: low`). (2) Cosmetic
  `process_sitemap_feed` state.json key cleanup (trailing-slash/dup-prefix; detection bug itself fixed -25). Not urgent.

## Daily rollups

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

### Earlier

- Rollups dropped from the FIFO window: 2026-05-11 .. 2026-12-25 (146 days). Recoverable from the repo history; anything durable should already be in `memory/lessons.md`.
