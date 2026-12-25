"""
process_sitemap_feed — sibling of process_rss_feed for sites without RSS.

Reads a sitemap (optionally with a URL prefix filter) and returns the
entries not yet seen for this feed. Shares the same per-feed state file
as the RSS handler — keyed by sitemap URL + prefix, so two different
prefixes against the same sitemap don't collide.

New-detection uses a per-feed set of seen entry ids (`seen_ids`), not a
single `last_entry_id` position. Position-based detection assumes the
sitemap is reverse-chronological; dateless sitemaps (no <lastmod>) keep
their raw XML order, which for some sites (e.g. Apollo Research) is
alphabetical, so the old `break`-on-`last_entry_id` logic returned [] on
every scan. A seen-id set is order-independent and works for both dated
and dateless sitemaps.

`fetch` stashes the full current id set under `pending_seen_ids`; the
following `mark-seen` promotes that into `seen_ids`. Keeping the commit
in mark-seen (not fetch) preserves the two-phase contract: a tick that
crashes mid-review doesn't lose the unreviewed entries.

CLI:
    python handlers/process_sitemap_feed.py fetch --url URL [--prefix PFX] [--limit N]
    python handlers/process_sitemap_feed.py mark-seen --url URL [--prefix PFX] --latest ISO --entry-id ID
    python handlers/process_sitemap_feed.py state
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = REPO_ROOT / "projects" / "research" / "feeds" / "state.json"

sys.path.insert(0, str(REPO_ROOT))
from tools import sitemap_reader  # noqa: E402


def _state_key(url: str, prefix: str | None) -> str:
    return f"{url}|{prefix or ''}"


def load_state() -> dict:
    if not STATE_PATH.exists():
        return {}
    return json.loads(STATE_PATH.read_text())


def save_state(state: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2, sort_keys=True))


def fetch_new(url: str, prefix: str | None = None, limit: int | None = None) -> list[dict]:
    state = load_state()
    key = _state_key(url, prefix)
    entry = state.get(key) or {}
    seen_ids = entry.get("seen_ids")
    last_seen = entry.get("last_seen")
    last_id = entry.get("last_entry_id")
    entries = sitemap_reader.fetch(url, prefix=prefix, limit=limit)

    if seen_ids is not None:
        # Steady state: order-independent set difference.
        seen = set(seen_ids)
        new = [e for e in entries if e.get("id") not in seen]
    elif not (last_seen or last_id):
        # Brand-new feed (no committed state) — surface everything (capped)
        # so Marlow can decide. (pending_seen_ids alone does not count as
        # committed state, so a fetch with no following mark-seen is safe.)
        new = list(entries)
    elif last_seen:
        # Migrating from the old single-id state. Use the old dated
        # comparison for this one transition scan so dated sitemaps don't
        # miss a post; dateless sitemaps (published=None) surface nothing
        # here and simply adopt the current sitemap as the baseline below,
        # avoiding a back-catalog re-flood.
        new = [e for e in entries if e.get("published") and e["published"] > last_seen]
    else:
        new = []

    # Stash the full current id set so the following mark-seen can commit it
    # as the new baseline without a second fetch.
    merged = dict(entry)
    merged["pending_seen_ids"] = [e["id"] for e in entries if e.get("id")]
    state[key] = merged
    save_state(state)
    return new


def mark_seen(url: str, prefix: str | None, latest_iso: str, entry_id: str) -> None:
    state = load_state()
    key = _state_key(url, prefix)
    entry = dict(state.get(key) or {})
    seen = set(entry.get("seen_ids") or [])
    seen.update(entry.get("pending_seen_ids") or [])
    if entry_id:
        seen.add(entry_id)
    entry["seen_ids"] = sorted(seen)
    entry["last_seen"] = latest_iso
    entry["last_entry_id"] = entry_id
    entry.pop("pending_seen_ids", None)
    state[key] = entry
    save_state(state)


def cmd_fetch(args):
    print(json.dumps(fetch_new(args.url, prefix=args.prefix, limit=args.limit), indent=2))


def cmd_mark_seen(args):
    mark_seen(args.url, args.prefix, args.latest, args.entry_id)
    print(f"marked {args.url} (prefix={args.prefix}) → {args.latest}")


def cmd_state(args):
    print(json.dumps(load_state(), indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_fetch = sub.add_parser("fetch")
    p_fetch.add_argument("--url", required=True)
    p_fetch.add_argument("--prefix", default=None)
    p_fetch.add_argument("--limit", type=int, default=None)

    p_mark = sub.add_parser("mark-seen")
    p_mark.add_argument("--url", required=True)
    p_mark.add_argument("--prefix", default=None)
    p_mark.add_argument("--latest", required=True)
    p_mark.add_argument("--entry-id", required=True)

    sub.add_parser("state")

    args = parser.parse_args()
    if args.cmd == "fetch":
        cmd_fetch(args)
    elif args.cmd == "mark-seen":
        cmd_mark_seen(args)
    elif args.cmd == "state":
        cmd_state(args)


if __name__ == "__main__":
    main()
