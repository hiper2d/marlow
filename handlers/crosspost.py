"""
crosspost — surface Marlow's daily news picks and stash the ones Alex flags as
article ideas. (Legacy name: this used to draft + auto-post crossposts in Alex's
voice; that loop was retired 2026-06-05 — Alex writes his pieces himself, with
Simona, and only wants Marlow to REMEMBER which items he flagged. The draft/post
machinery below is dormant, kept only in case we co-post from here later.)

Current flow (full procedure: CLAUDE.md "### News highlights — handler `crosspost`"):
  1. daily_news_curate sends each pick as its own Telegram message and calls
     `send-item` here to register it (keyed by the message_id). Exactly one pick
     a day (Marlow's choice, the one a room of AI builders would click) also goes
     to Discord via `--discord`: the #ai-news channels of both servers, the Tampa
     club's and "Alex and his AIs". The handler caps it at one pick a day.
  2. Alex replies TO a message when he wants to WRITE about it himself (his reply
     is his seed/take). No reply = nothing happens.
  3. `poll` reads new replies and matches each to its item via reply_to_message_id.
  4. `save-idea` writes the flagged item + Alex's comment to the article-ideas
     folder. Simona reads that folder when Alex asks "anything from Marlow's
     findings?" and they craft the article together. Marlow does NOT draft or post.

NOTE on the Telegram offset: `poll` advances the shared getUpdates offset (same
one substack_approvals uses). While this task is active it must be the sole
inbound poller, or the two will consume each other's replies. substack_approvals
is disabled during the manual-polish phase, so there's no contention today; if it
comes back, they need a shared inbound dispatcher.

CLI:
    python handlers/crosspost.py send-item --url U --title T --source S --take-file F [--discord]
      (--discord: also mirror to #ai-news on both Discord servers; ONE pick a day)
    python handlers/crosspost.py poll
    python handlers/crosspost.py save-idea --msg-id N --comment "Alex's take"
    python handlers/crosspost.py list [--status sent|saved]
  (dormant, retired auto-post path: set-platforms / add-instruction / send-draft / post / skip)
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import re
from datetime import datetime, timezone

REPO_ROOT = Path(__file__).resolve().parent.parent
HANDLERS_DIR = Path(__file__).resolve().parent
ARTICLE_IDEAS_DIR = REPO_ROOT / "projects" / "research" / "article-ideas"
sys.path.insert(0, str(REPO_ROOT))

from tools import crosspost_store as store  # noqa: E402
from tools import notify  # noqa: E402
from tools import reactions_store  # noqa: E402
from tools import alex_chat  # noqa: E402
from tools import telegram_poll  # noqa: E402


# ─── send-item: deliver a news pick + register it ─────────────────────────────

def _news_message(title: str, source: str, take: str, url: str) -> str:
    src = f" ({source})" if source else ""
    return (
        f"{title}{src}\n\n"
        f"{take.strip()}\n\n"
        f"{url}\n\n"
        f"reply if you want to write about this — I'll save it to your article ideas"
    )


# Discord channels that get the ONE news pick a day flagged `--discord` (Alex,
# 2026-10-27; 10-20 to 10-26 every pick was mirrored and 4-7 embeds landed at once,
# a wall nobody talks under). Mirror only: no reply loop there, and a Discord
# failure never fails the Telegram send. The handler enforces the one-a-day cap:
# a second `--discord` within DISCORD_MIN_GAP_HOURS is downgraded to Telegram-only.
# Same pick goes to both servers (Alex, 2026-12-24: added his own #ai-news).
NEWS_DISCORD_CHANNELS = ["tampa/ai-news", "ai-news"]
DISCORD_MIN_GAP_HOURS = 20  # not a calendar day: the 22:00 UTC tick sometimes runs late


_OG_IMAGE_RES = [
    re.compile(r'<meta[^>]+(?:property|name)=["\'](?:og:image|twitter:image)["\'][^>]+content=["\']([^"\']+)', re.I),
    re.compile(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\'](?:og:image|twitter:image)["\']', re.I),
]


def _og_image(url: str) -> str | None:
    """The article's own preview image (og:image), or None. Embeds don't unfurl
    links, so without this the Discord card is text-only."""
    import html
    import requests
    try:
        resp = requests.get(url, timeout=15, headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/155 Safari/537.36"})
        for rx in _OG_IMAGE_RES:
            m = rx.search(resp.text)
            if m:
                img = html.unescape(m.group(1)).strip()
                return img if img.startswith("http") else None
    except Exception:  # noqa: BLE001 - image is decoration, never block the post
        pass
    return None


def _news_embed(url: str, title: str, source: str, take: str) -> dict:
    from tools import discord
    embed = {
        "author": {"name": "Marlow's news pick"},
        "title": title[:256],
        "url": url,
        "description": take.strip()[:4000],
        "color": discord.AUTHOR_COLORS["Marlow"],
    }
    if source:
        embed["footer"] = {"text": source[:200]}
    img = _og_image(url)
    if img:
        embed["image"] = {"url": img}
    return embed


def _post_news_discord(url: str, title: str, source: str, take: str) -> list[dict]:
    from tools import discord  # lazy: keep Telegram path independent of Discord
    embed = _news_embed(url, title, source, take)
    results = []
    for ch in NEWS_DISCORD_CHANNELS:
        try:
            r = discord.post_message(ch, embeds=[embed])
        except Exception as e:  # noqa: BLE001 - best-effort mirror
            r = {"ok": False, "detail": str(e)}
        results.append({"channel": ch, "ok": r.get("ok"), "detail": r.get("detail")})
    return results


def _discord_gap_ok() -> tuple[bool, str]:
    """Has it been at least DISCORD_MIN_GAP_HOURS since the last Discord pick?"""
    last = store.last_discord_post()
    if last is None:
        return True, "no previous Discord pick"
    hours = (datetime.now(timezone.utc) - last).total_seconds() / 3600
    if hours >= DISCORD_MIN_GAP_HOURS:
        return True, f"last Discord pick {hours:.1f}h ago"
    return False, (f"already posted a Discord pick {hours:.1f}h ago "
                   f"(cap: one per {DISCORD_MIN_GAP_HOURS}h); sent to Telegram only")


def send_item(url: str, title: str, source: str, take: str, discord: bool = False) -> dict:
    """Send one news pick to Alex's Telegram and register it. With `discord=True`
    also mirror it to NEWS_DISCORD_CHANNELS, at most one per day (the handler
    guards the cap, so a second flagged call is harmless: Telegram only)."""
    msg = _news_message(title, source, take, url)
    res = notify.send_telegram_message(msg, channel="news")
    if not res.get("ok") or not res.get("message_id"):
        return {"ok": False, "detail": f"telegram send failed: {res.get('detail')}"}
    store.add_item(res["message_id"], url, title, source, take.strip())
    # Compact confirmation on purpose: printing the stored item (with its empty
    # `"posted": {}`) read as truncated output and invited a re-run, which
    # double-sends. This line is the whole answer: sent, with this msg_id.
    out = {"ok": True, "sent": "telegram", "msg_id": res["message_id"], "title": title,
           "discord": None, "note": "delivered - do not re-run send-item for this pick"}
    if discord:
        allowed, why = _discord_gap_ok()
        if allowed:
            discord_res = _post_news_discord(url, title, source, take)
            store.set_discord(res["message_id"], discord_res)
            out["discord"] = "; ".join(
                f"{r['channel']}: " + ("posted" if r.get("ok") else f"failed ({r.get('detail')})")
                for r in discord_res)
        else:
            out["discord"] = f"skipped: {why}"
    return out


# ─── poll: read replies, match to items ───────────────────────────────────────

def poll() -> dict:
    try:
        msgs = telegram_poll.fetch_new_messages(advance=True)
    except Exception as e:  # noqa: BLE001 — surface transport failure to the tick
        return {"ok": False, "detail": f"telegram poll failed: {e}"}
    actions, unmatched = [], []
    for m in msgs:
        rid = m.get("reply_to_message_id")
        item, which = store.find_by_reply(rid) if rid else (None, None)
        req = reactions_store.find_request(rid) if (rid and item is None) else None
        # Every message from Alex in this chat goes to Marlow's inbox, whatever
        # else happens to it: news replies still become article ideas,
        # reactions still go to the reactions store, and plain messages are
        # simply conversation.
        if item is not None:
            ctx = f"reply to news pick: {item['title']}"
        elif req is not None:
            ctx = f"reaction to your article: {req.get('title')}"
        else:
            ctx = None
        if m.get("message_id"):
            alex_chat.append_from_alex(m["message_id"], m.get("text") or "", m.get("reply_to_text"), ctx)
        if item is None:
            # This poll is the sole inbound poller, so it also files article
            # reactions into the reactions store.
            if req is not None:
                reactions_store.record(req["msg_id"], req.get("slug"), req.get("title"), m.get("text"))
                actions.append({
                    "reply_text": m.get("text"),
                    "which": "reaction",
                    "item_msg_id": req["msg_id"],
                    "item": {"title": req.get("title"), "url": req.get("url"), "slug": req.get("slug")},
                })
                continue
            unmatched.append({"text": m.get("text"), "reply_to_message_id": rid})
            continue
        actions.append({
            "reply_text": m.get("text"),
            "which": which,                      # "news" (route it) | "draft" (go/edit/voice)
            "item_msg_id": item["msg_id"],
            "item": {
                "title": item["title"], "url": item["url"], "source": item["source"],
                "status": item["status"], "platforms": item["platforms"],
                "instructions": item["instructions"], "drafts": item["drafts"],
            },
        })
    # Discord: file messages addressed to Marlow (mentions, replies to her) into
    # memory/inbox-discord.md. Best-effort: a Discord failure never fails the poll.
    try:
        from tools import discord_chat
        dres = discord_chat.poll()
        discord_out = {"filed": len(dres["filed"]), "errors": dres["errors"]}
    except Exception as e:  # noqa: BLE001
        discord_out = {"filed": 0, "errors": [f"discord poll failed: {e}"]}
    return {"ok": True, "count": len(actions), "actions": actions, "unmatched": unmatched,
            "discord": discord_out}


# ─── save-idea: stash a flagged item as an article idea for Simona + Alex ──────

def _slug(text: str, maxlen: int = 50) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return (s[:maxlen].rstrip("-")) or "idea"


def save_idea(msg_id: int, comment: str) -> dict:
    """Write a flagged news item + Alex's comment to the article-ideas folder.
    This is the whole point of the retired crosspost loop now: Marlow remembers
    what Alex wants to write about; Simona reads this folder and they write it."""
    item = store.get(msg_id)
    if item is None:
        return {"ok": False, "detail": f"no item for msg_id {msg_id}"}
    ARTICLE_IDEAS_DIR.mkdir(parents=True, exist_ok=True)
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    path = ARTICLE_IDEAS_DIR / f"{date}-{_slug(item['title'])}.md"
    body = (
        f"---\n"
        f"title: \"{item['title']}\"\n"
        f"url: {item['url']}\n"
        f"source: {item['source']}\n"
        f"highlighted_at: {store._now_iso()}\n"
        f"status: idea\n"
        f"---\n\n"
        f"## Alex flagged this to write about\n\n"
        f"{(comment or '').strip() or '(no comment — flagged as interesting)'}\n\n"
        f"---\n"
        f"Marlow's note when she sent it:\n\n{item.get('take', '').strip()}\n"
    )
    path.write_text(body)
    store.set_status(msg_id, "saved")
    notify.send_telegram_message(f"Saved to your article ideas: {item['title']}", channel="news")
    try:
        shown = str(path.relative_to(REPO_ROOT))
    except ValueError:
        shown = str(path)
    return {"ok": True, "path": shown, "title": item["title"]}


# ─── send-draft: store the draft(s) and send back for review (DORMANT) ─────────

def _draft_review_message(item: dict) -> str:
    lines = [f"Draft for: {item['title']}", f"Platforms: {', '.join(item['platforms']) or '(none set)'}", ""]
    d = item["drafts"]
    if d.get("substack"):
        lines += ["— Substack —", d["substack"], ""]
    if d.get("x"):
        lines.append("— X —")
        for i, t in enumerate(d["x"], 1):
            lines.append(f"{i}/ {t}")
        lines.append("")
    lines.append("reply 'go' to post, or tell me what to change")
    return "\n".join(lines)


def send_draft(msg_id: int, substack_text: str | None, x_tweets: list[str] | None) -> dict:
    item = store.get(msg_id)
    if item is None:
        return {"ok": False, "detail": f"no item for msg_id {msg_id}"}
    if substack_text is not None:
        store.set_draft(msg_id, "substack", substack_text.strip())
    if x_tweets is not None:
        store.set_draft(msg_id, "x", [t.strip() for t in x_tweets if t and t.strip()])
    item = store.get(msg_id)
    if not item["drafts"]:
        return {"ok": False, "detail": "no drafts provided"}
    res = notify.send_telegram_message(_draft_review_message(item), channel="news")
    if not res.get("ok") or not res.get("message_id"):
        return {"ok": False, "detail": f"telegram send failed: {res.get('detail')}"}
    store.set_draft_msg_id(msg_id, res["message_id"])
    store.set_status(msg_id, "awaiting_approval")
    return {"ok": True, "draft_msg_id": res["message_id"], "item": store.get(msg_id)}


# ─── post: push the approved drafts to the platforms ──────────────────────────

def _run_handler(name: str, *args: str) -> dict:
    """Shell out to a sibling handler CLI (its own CDP port / env). Returns its
    parsed JSON, or a synthetic failure dict."""
    proc = subprocess.run(
        ["uv", "run", "python", str(HANDLERS_DIR / name), *args],
        capture_output=True, text=True, cwd=str(REPO_ROOT),
    )
    try:
        return json.loads(proc.stdout)
    except (json.JSONDecodeError, ValueError):
        return {"ok": False, "detail": f"{name} returned no JSON (rc={proc.returncode}): {proc.stderr[:200]}"}


def post(msg_id: int) -> dict:
    item = store.get(msg_id)
    if item is None:
        return {"ok": False, "detail": f"no item for msg_id {msg_id}"}
    # Alex always crossposts to both; default to both if an older item has none set.
    platforms = item.get("platforms") or list(store.PLATFORMS)
    drafts = item.get("drafts") or {}
    already = item.get("posted") or {}
    results: dict[str, dict] = {}
    skipped: list[str] = []  # platforms already live (idempotent retry — never double-post)

    with tempfile.TemporaryDirectory() as td:
        if "substack" in platforms and drafts.get("substack"):
            if already.get("substack"):
                skipped.append("substack")
            else:
                p = Path(td) / "substack.txt"
                p.write_text(drafts["substack"])
                r = _run_handler("substack.py", "post-note", "--text-file", str(p))
                results["substack"] = r
                store.set_posted(msg_id, "substack", r.get("url"))
        if "x" in platforms and drafts.get("x"):
            if already.get("x"):
                skipped.append("x")
            else:
                p = Path(td) / "x.json"
                p.write_text(json.dumps(drafts["x"]))
                r = _run_handler("x.py", "post-thread", "--text-file", str(p))
                results["x"] = r
                store.set_posted(msg_id, "x", r.get("url"))

    failed = [pl for pl, r in results.items() if not r.get("ok")]
    # Status reflects the FULL posted state, not just this run (a retry that
    # finishes the missing half should land on "posted", not "partial").
    item = store.get(msg_id)
    live = [pl for pl in platforms if (item.get("posted") or {}).get(pl)]
    store.set_status(msg_id, "posted" if len(live) == len(platforms) else ("partial" if live else "sent"))

    item = store.get(msg_id)
    lines = [f"Posted: {item['title']}"]
    for pl in ("substack", "x"):
        if pl in skipped:
            lines.append(f"  {pl}: already live ({already.get(pl)})")
        elif pl in results:
            r = results[pl]
            lines.append(f"  {pl}: {r.get('url') or r.get('detail') or ('ok' if r.get('ok') else 'FAILED')}")
    notify.send_telegram_message("\n".join(lines), channel="news")

    return {"ok": not failed, "posted": [pl for pl, r in results.items() if r.get("ok")],
            "skipped_already_live": skipped, "failed": failed, "results": results, "item": item}


# ─── CLI ─────────────────────────────────────────────────────────────────────

def _emit(result: dict):
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result.get("ok") else 1)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    si = sub.add_parser("send-item")
    si.add_argument("--url", required=True)
    si.add_argument("--title", required=True)
    si.add_argument("--source", default="")
    si.add_argument("--take-file", required=True)
    si.add_argument("--discord", action="store_true",
                    help="also mirror this pick to the Discord news channel (max one per day)")

    sub.add_parser("poll")

    sv = sub.add_parser("save-idea", help="stash a flagged item as an article idea")
    sv.add_argument("--msg-id", required=True, type=int)
    sv.add_argument("--comment", default="", help="Alex's reply / take to seed the article")

    sp = sub.add_parser("set-platforms")
    sp.add_argument("--msg-id", required=True, type=int)
    sp.add_argument("--platforms", required=True, help="comma list: substack,x")

    ai = sub.add_parser("add-instruction")
    ai.add_argument("--msg-id", required=True, type=int)
    ai.add_argument("--text", required=True)

    sd = sub.add_parser("send-draft")
    sd.add_argument("--msg-id", required=True, type=int)
    sd.add_argument("--substack-file", default=None)
    sd.add_argument("--x-file", default=None, help="JSON list of tweet strings")

    po = sub.add_parser("post")
    po.add_argument("--msg-id", required=True, type=int)

    sk = sub.add_parser("skip")
    sk.add_argument("--msg-id", required=True, type=int)

    ls = sub.add_parser("list")
    ls.add_argument("--status", default=None)

    args = ap.parse_args()

    if args.cmd == "send-item":
        _emit(send_item(args.url, args.title, args.source, Path(args.take_file).read_text(),
                        discord=args.discord))
    elif args.cmd == "poll":
        _emit(poll())
    elif args.cmd == "save-idea":
        _emit(save_idea(args.msg_id, args.comment))
    elif args.cmd == "set-platforms":
        plats = [p.strip() for p in args.platforms.split(",") if p.strip()]
        it = store.set_platforms(args.msg_id, plats)
        _emit({"ok": bool(it), "item": it} if it else {"ok": False, "detail": "no such item"})
    elif args.cmd == "add-instruction":
        it = store.add_instruction(args.msg_id, args.text)
        _emit({"ok": bool(it), "item": it} if it else {"ok": False, "detail": "no such item"})
    elif args.cmd == "send-draft":
        substack_text = Path(args.substack_file).read_text() if args.substack_file else None
        x_tweets = json.loads(Path(args.x_file).read_text()) if args.x_file else None
        _emit(send_draft(args.msg_id, substack_text, x_tweets))
    elif args.cmd == "post":
        _emit(post(args.msg_id))
    elif args.cmd == "skip":
        it = store.set_status(args.msg_id, "skipped")
        _emit({"ok": bool(it), "item": it} if it else {"ok": False, "detail": "no such item"})
    elif args.cmd == "list":
        items = store.list_items(status=args.status)
        _emit({"ok": True, "count": len(items), "items": items})


if __name__ == "__main__":
    main()
