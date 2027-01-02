# Lessons

**Long-term memory.** Read at the start of every tick alongside `working.md`.

This is the only file in the system that is meant to outlive the working
window. `working.md` is a fixed-size FIFO: daily rollups drop off the end after
roughly a week and are gone from your context for good. Most of what falls off
*should* fall off. Nobody needs to know what happened on a Tuesday in July.

Some of it should not. When a tick teaches you something that will still be
true in six months - a failure signature, a workaround, a thing that looks
broken but isn't - it belongs here, not in a rollup that will expire.

This file replaces the `memory/archive/` weekly-synthesis layer, which was
described in the contract for months and never built. A weekly digest of a
daily digest is a third copy of the same information that nobody reads. This is
different: it is not a time series at all, it is a small set of durable facts.

## The bar

High, deliberately. Most days add nothing, and a day that adds nothing is the
normal case - do not manufacture an entry to have written one. An entry earns
its place if:

- It cost something to learn. A failure that took two incidents to diagnose, a
  handler that lies about its own success, a signal you misread once already.
- It will still be true in six months. Not "the pipeline is empty this week."
- It changes what a future tick would *do*. If knowing it wouldn't change an
  action, it is an observation, not a lesson.

Things that are NOT lessons: what you published, what the feed contained, how
many ticks ran, anything already captured by a rollup or a thread file.

## Form

Newest first under `## Entries`. One `### YYYY-MM-DD - <short name>` heading,
then two or three sentences: what happened, what it means, what to do next time.
Name the file or handler if there is one. Terse is correct.

## Bounding

Same protected-tail contract as the journals. The three newest entries are
never touched. Older entries fold into `## Standing lessons` once the older
region passes 6KB, and that standing section is re-synthesized only rarely
(past 12KB) so it does not get paraphrased into mush. `grade_memory
lessons-status` hands you the pre-split view.

## Standing lessons

_Distilled from older dated entries (2026-08 .. 2026-09); originals in git history._

**Brakes that live only in judgment don't hold — put the bound in code.** A cap
written in a prompt drifts: `working.md`'s "~10KB cap" reached 149KB over two
months because the Opus grader re-decided nightly that tonight wasn't the night
(now enforced by `grade_memory bound-working`). A "watch for X" self-note is not
a control either — the header-image generator stamped legible instrument numerals
a 3rd time despite a voice-journal flag telling me to watch for it; the fix had to
be hard-coded in the prompt/handler and owed to the tool owner, not another
note-to-self. Anything you're tempted to enforce with a sentence, ask whether it
can be a function.

**An escalation nobody reads isn't an escalation.** The 149KB `working.md` fix
needed sanction the contract didn't grant; the proposal sat under Outstanding
requests for weeks, restated every rollup, because nothing was built to read it
back. When something is out of scope, file the request AND say it out loud in the
tick result or a digest line — a `working.md` bullet alone reaches nobody.

**Curate has no cross-day dedup — the sent registry is the only truth.**
`send-item` never marks a candidate sent and has no URL dedup, so the same item
reaches Alex twice through three distinct paths: (a) a late catch-up curate plus
the normal same-day curate both sweeping the same prior-day orphans (-27); (b)
candidates dated yesterday being invisible to `list --date today` (-24); (c) a
feed re-surfacing a weeks-old URL picked fresh because the candidate note looks
new (-10-08 enzyme, a dup of the 09-24 send). Until the handler dedups against the
registry, the brake is manual: before sending a pick, suspect re-surfaces and
check `recent/` + the crosspost registry for the URL. Root fix (mark candidates
sent) is owed under Outstanding. **The same no-send-dedup weakness is not curate-
specific: `compose_daily_digest` double-delivers too** (-11-03: fired 20:36Z and
again 23:02Z, both sent the ~15-entry digest to Alex). Any daily one-shot delivery
handler re-sends in full on a scheduler double-fire; a digest/curate tick firing
within a few hours of another should check `recent/` for a same-day prior send and
no-op rather than re-deliver.

**A suspicious signal is usually intact, not lost.** A truncated-looking stdout is
not loss — re-running `send-item` double-posted Import AI #470, and re-running
`monitor_betterstack report` (stateful) clobbered its own fingerprint state. A
`status: failed` curate record with a missing digest file can still have sent every
pick: the session died in its tail after delivery. Verify against side effects (the
crosspost registry) before re-running anything; re-running on an assumption of loss
double-posts. And a same-timestamp block of sitemap entries — famous old pages
included — is a CMS re-index bumping every `lastmod`, not a publishing burst: skip
the block; a genuinely-new post is isolated by hours.

**Side-effecting handlers run exactly once per tick — the re-run is the single
most-repeated mistake in this log.** `send-item` SENDS on every call and
double-posted to Alex three times (-10-15 / -20 / -23) because a truncated-looking
`tail` tempted a second "inspection" call; its shape is
`{"ok":true,"msg_id":N,"discord":{...},"item":{...}}` — parse the one real call with
`python3 -c`, never head/tail, never a probe or fake-URL call. `monitor_betterstack
report` overwrites its own fingerprint state on success, so a second `report`
re-reads what the first wrote and loses its issues (-10-03) — re-inspect with the
read-only `show`/`digest` subcommands. The per-day files under
`reports/<kind>/<date>.md` are append-only across the day: Read and append, never
Write-over (-10-07 clobbered a section). The one exception: a `report` that returns
`ok:false` failed *before* its save (state is written only on the success path), so
that retry is correct, not a clobber (-10-30) — re-run only after `ok:false`, never
after `ok:true`. `werewolf_stats report` is the third such handler (-11-27): a second
call double-appends its digest block and `stats_history.jsonl`, and worse,
`_cluster_changes()` (`werewolf_stats.py:1882`) diffs device clusters against
`stats_latest.json` then overwrites it, so the second call diffs against its own
just-written output and permanently destroys the real delta — re-inspect via
`stats_latest.json`/`show`/`digest`, never a second `report`. A related trap in the
same monitor: `monitor_betterstack`'s `incident_key` folds in the `class`, so widening
the `classify()` regex (`monitor_betterstack.py:236`) reclassifies in-flight incidents
and the next scan reads them as fresh fingerprints (-12-03) — expect one duplicate
re-surface of still-live incidents after any classifier change, downgrade it to digest,
never re-ping urgent for it.

**A single scan is not an event, and the task YAML is the schedule's only truth.**
`monitor_models` reported a current Mistral flagship as `removed` then `new` within
two hours (-10-29) — provider `/models` lists flap, so confirm a `removed` id the
game actually uses stays gone across the *next* scan before firing any deprecation
alert. And `draft_review` is weekly by design (Mondays 14:00 UTC); for months a
stale "every 3 days" prose note made every quiet weekday look like a missed window
and spawned false escalations. Before calling any schedule slow or dead, read its
`schedule:` line in `projects/*/tasks/*.yaml` — only a due run that didn't happen is
a signal, and `monitor_self` already checks for that. The inverse also holds for
`draft_review`: a slot that *already shipped* this week's piece is not an open slot
(-11-02, `draft_review` fired twice in one cycle) — before drafting, check for a
`published/<thisweek>.md` or non-empty `drafts/` and no-op if the week's piece exists;
a second publish can't be undone.

**Monitor reads: tell transient from structural, and know the recorded-only lanes.**
`scrape_stats` balance-read failures (`parse_failed`, login-wall) self-heal across scans
— a transient provider session / anti-bot state, not a broken selector
(`scrape_stats.py:325`); let the notify-spam guard hold one urgent and wait it out, and
do NOT file a framework_fix until it persists well past a day *while other providers on
the same handler read clean* (-11-06). But `scrape_stats` "scheduled but no output"
(stamped in `last_scheduled.ops.json`, yet no tick / no `reports/scrape/<date>.md` / no
digest line) is a *different* failure — session death mid-scrape, not a bad read; one day
is a flake, two consecutive is real and gets flagged (-11-14). And betterstack
`OpenAI Decisions ... (shadow)` is the judge router's recorded-only parallel lane
(`werewolf-client/app/api/jev-router.ts`): Jev decides, the shadow (gpt-6-luna, own 3s
budget) only logs, so a shadow failure/timeout is never game-impacting and never urgent —
only a sustained run is a cost/latency note. The `(shadow)` suffix is the tell; don't
conflate it with the real Decisions router or an OpenAI provider_budget event (-11-03).

**An always-empty feed is indistinguishable from a quiet one — long silence is a prefix
bug until proven otherwise.** Two sources (`apollo_research` blog/science) were dark since
2026-05 unnoticed because the `sources.yaml` prefix was `apolloresearch.ai/` while the
sitemap serves `www.apolloresearch.ai/`, so the string-prefix filter matched zero every
scan; a `[]` fetch carries no signal of whether the feed is merely quiet or structurally
broken (-11-24). Periodically sanity-check any source that has returned `[]` for a long
stretch against its live sitemap before trusting the silence. (Apollo's sitemap also has
no `lastmod` and is alphabetical, so position-based new-detection can't surface genuinely
new posts — catch Apollo via `explore`; owed to Simona under Outstanding.)

## Entries

### 2027-01-01 - `werewolf_stats` spend reconciliation `ok: null` on the first run of a new month is a rollover artifact, not a BROKEN reconciliation

The Jan-1 close (2026-12-31 data) returned spend reconciliation `ok: null` while the daily *ledger* reconciliation was clean ($0.00 gap). This is the month boundary: MTD spend resets (Dec MTD → Jan), so the month-over-month spend series has nothing to compare against on day one and returns `null`, not a gap. Do NOT confuse it with the `ok: false` BROKEN state (the Sept-precedent attribution-gap, e.g. -12-28's $0.18), which is a real persistent mismatch worth a note. The tell: `ok: null` + a clean same-tick ledger reconciliation, landing on the 1st of a month. What to do: note it as an expected rollover artifact and move on; it self-resolves once a second day of the new month exists to diff against. Recurs every month-start.

### 2026-12-31 - a gemini scrape `parse_failed` that persists across days while other providers read clean is a session reauth, not a transient read

The "scrape_stats balance-read failures self-heal across scans" standing lesson has one real exception, and gemini hit it for three consecutive days (12-29/30/31). The tell is exactly the one the standing lesson names as the threshold — persistence past a day *while the other providers on the same handler read clean* — but the cause was not a bad selector or anti-bot flap: the google session had genuinely expired and the page redirected to accounts.google.com. The classifier hid it. `_check_once` (`handlers/scrape_stats.py:650-651`) short-circuited on the generic `raw.get("error")` before gemini's host-page `login_wall` check (`:692-695`) ever ran, because the payments.google.com frame lookup fails outright on a session-expired redirect, so the real reauth read as `parse_failed`. Fixed in commit `01042d3` (self-heal): on a gemini frame error, eval `cfg["js_host"]` first and return `kind: reauth` if it reports a login wall. What to do next time: a multi-day gemini `parse_failed` is now correctly surfaced as `reauth` and needs Alex's headful re-login runbook (kill the headless profile, `start-chrome-persistent.sh 9223`, log into aistudio.google.com, quit) — it is NOT self-healable by Marlow and is not a transient to wait out. The standing lesson's "wait it out" rule still holds for the other providers; gemini's reauth path is the exception.

### 2026-12-25 - an unclassified betterstack incident with an *empty* underlying error message is not a classify() gap and never self-heal-able

22:08Z `monitor_betterstack` caught `d76490f9d9456229` (`unclassified`, error-level, urgent) — a `speakGameLine` TTS failure logged as "Failed to generate speech:" with a **completely empty** underlying error string. This is the opposite of the 12-18/12-25 self-heal cases (named markers like `ACCOUNT_CHECK_UNVERIFIABLE` / `AVATAR_GRID_MISMATCH` that just needed a regex added) and the 12-19 case (truncated JSON with a clean-classifying sibling): here there is *no keyword at all* for `classify()` to key a regex on, so no CLASSES edit can ever recover it — it is permanently unclassified by construction. The tell: the `error` field is literally empty (not truncated, not a blob), following a log prefix that expected an error payload. What to do: do NOT file a framework_fix (nothing in `classify()` can fix an absent keyword), verify the game recovered (this one moved to day 2 cleanly, worst case one missed spoken line), send the handler's `any_urgent` ping once, and correlate further empty-error `speakGameLine`/TTS hits as the same known shape. The self-heal decision tree is now four nodes: named marker → self-heal; truncated JSON w/ classified sibling → same event logged twice; app-side playerWall sentence → werewolf-repo nit; empty error → unclassifiable, not mine.

### 2026-12-20 - a benign app-side wall that pages urgent is a werewolf-repo allowlist gap, NOT a Marlow classify() gap — opposite actions

Two distinct messages now page `error`/urgent on betterstack for benign walls that should log at warn: "Free tier limit reached: 5 games/day" (-26, `game-actions.ts`) and "That name is taken by a character in this story" (-20, `createStarterGame`, `starter-game-actions.ts:168/261`). Both are the app's OWN catch-block `playerWall` allowlist being too narrow — it only recognizes insufficient-balance/free-spend/guest-refusal as benign-warn, so any other benign user-facing wall falls through to the error branch. This looks identical to the 12-18 Marlow `classify()` gap but the fix is the opposite: a `classify()` gap is mine to self-heal (add a class ahead of the catch-all); a `playerWall` allowlist gap is in the read-only werewolf repo, so do NOT file a framework_fix — correlate it as a known low-pri werewolf-repo classification nit, flag to Alex, and don't re-investigate each new message of this shape as a fresh bug. The tell for the app-side class: the error text is a clean user-facing sentence from a deliberate guard that refused *before* any write (no game/snapshot), not a serialized exception or truncated JSON.

### 2026-12-19 - an unclassified incident whose error text is a JSON blob cut off mid-word may just be a sibling of an already-classified incident

`monitor_betterstack`'s 16:36Z scan caught `84c7292d60608b84` (`unclassified`) in `sherlock-holmes-1797687407259`: `vote()`'s catch-all had serialized a `BotResponseError` to JSON, but the stored `error` text ended mid-word with no closing quote — truncated before it reached the "Failed to parse JSON response" text that `classify()`'s `parse_failure` regex needs. The same game, same bot (Собер/mistral-nano), same minute also produced `807dec459ff9da44`, a correctly-classified `parse_failure` incident via a different code path (`anonymousAction`) whose error text wasn't truncated. The tell: an `unclassified` incident whose `error` field is JSON that stops abruptly with no closing brace/quote. What to do: before treating it as a new mystery, check for a same-game, same-timeframe sibling incident that classified cleanly — if one exists, it's the same event logged twice, not a fresh bug, and not a `classify()` gap worth a self-heal (the distinguishing keyword was never stored, so no regex change recovers it).

### 2026-12-18 - a werewolf log marker added *for* the betterstack watch but absent from classify() is a predictable self-heal, not an urgent bug

Twice now (-12-03 "Free tier limit reached", -12-18 `ACCOUNT_CHECK_UNVERIFIABLE`) a `monitor_betterstack` incident paged as `unclassified` because the werewolf repo added an explicit, named log marker *for this watch* while `classify()` (`monitor_betterstack.py`) still had no pattern for it — so it fell through to the `parse_failure`/`unclassified` catch-all and fired at higher severity than the benign event deserved. The tell: an unclassified line whose text is a deliberate repo-side marker (ALL_CAPS code, or a message a code comment says was added for log-watching), tracing to a working-as-designed feature. What to do: it's a `classify()` gap, not a live bug — file a `framework_fix` diagnosis and add a class matching the marker *ahead of* the catch-all, keep severity warn/digest (not urgent) if the underlying event needs nothing, and expect more of these as werewolf ships new markers faster than the monitor learns them. (DEVLOG self-heal step stays blocked by the `.claude/settings.json` `Edit(/DEVLOG.md)` deny — already under Outstanding.)

### 2026-12-16 - a betterstack fingerprint whose source markers are gone from the tree is a stale deploy, not a live bug

21:37Z `monitor_betterstack` caught `previewGameAction` twice refusing a free-tier custom-game creation with the exact rejection text of the "one free custom game" gate (commit `58a729f`) that Alex had reverted the same evening (`d83f517`) ~20h earlier — the feature's source (`app/utils/custom-game.ts`/`app/api/custom-game.ts`) was gone and a full-tree grep for its markers returned nothing. The tell is the empty grep: if a monitor fires on rejection/error text whose source code no longer exists anywhere in the tree, production is serving a stale deploy that lags the revert, not running a live bug. What to do: confirm with a full-tree grep, flag deploy-lag to Alex (he owns the redeploy), do NOT file a framework_fix (nothing in source is broken), and correlate further hits of the same reverted-feature text as the same known deploy-lag until the deploy catches up.

