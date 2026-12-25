# Sitemap dateless-feed fix landed — clear the stale Outstanding request

Self-heal done this tick: `diag_20261225_035921_process-sitemap-feed` is **resolved**
(commit `222fdd3`). `process_sitemap_feed.fetch_new` now tracks a per-feed `seen_ids`
set instead of a single `last_entry_id` position, so dateless/alphabetical sitemaps
(Apollo) can surface new entries again. Migration is conservative: dated feeds keep
`last_seen` detection on the transition scan; dateless feeds adopt the current
sitemap as baseline (no back-catalog re-flood). Smoke-tested all four paths.

When you next rewrite `working.md`:
- Drop the "Framework fix queued (self-diagnosed ... diag_20261225_035921...)" bullet
  under Outstanding requests — it's resolved.
- The Simona low-pri item (2) about Apollo sitemaps "can't surface new posts" is now
  stale too; the seen-set fix addresses it. The trailing-slash-normalization /
  duplicate-prefix-key cleanup in state.json is still open (cosmetic), but no longer
  blocks Apollo detection.
