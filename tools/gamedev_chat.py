"""
gamedev_chat - the #marlow-corp conversation, carried by the driver.

The gamedev session is sandboxed and has no Discord token. So driver/tick.sh does
the talking, outside the session, and the session only reads and writes files in
the game folder ($MARLOW_GAME_DIR/chat/):

    chat/new/<msg_id>.md      messages from Alex she hasn't handled yet
    chat/outbox/<name>.md     what she wants to say; <name>.png/.jpg is attached
    chat/log.md               the whole conversation, both sides
    chat/sent/                outbox files after delivery

  poll     before a session: file Alex's new messages. No tag needed: every message
           he writes in the channel counts. Everyone else is ignored.
           If something is new, queue one `gamedev_chat` session to answer it.
  settle   after a session that finished: move the messages it was shown to the log,
           then post the outbox.

The channel is public since 2026-12-24 (Alex opened it: others may want to watch).
Anyone can read and write there, but only Alex's messages are filed. Nothing here
goes to the daily digest or the marlow repo: plot details stay behind spoiler bars
in the channel and out of everything else.

CLI: python tools/gamedev_chat.py poll | settle [--failed]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
import requests  # noqa: E402
from tools import discord  # noqa: E402

CHANNEL = "marlow-corp"
ALEX_ID = "215111151699099648"      # server owner; the only person who directs the game
STATE = REPO_ROOT / "tasks" / "gamedev_chat_state.json"
MAX_ATTACHMENT = 60_000             # Discord turns a long paste into message.txt
DISCORD_LIMIT = 1900
OPENERS_PER_DAY = 1                 # messages she starts when Alex hasn't written
POSTS_PER_SETTLE = 6
IMAGE_EXT = (".png", ".jpg", ".jpeg")
MAX_IMAGE = 8_000_000


def _now() -> datetime:
    return datetime.now(timezone.utc)


def chat_dir() -> Path:
    raw = os.environ.get("MARLOW_GAME_DIR")
    if not raw:
        raise SystemExit("MARLOW_GAME_DIR is not set (driver/agent.conf)")
    d = Path(raw).expanduser() / "chat"
    for sub in ("new", "outbox", "sent"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    return d


def _load() -> dict:
    try:
        return json.loads(STATE.read_text())
    except (OSError, ValueError):
        return {}


def _save(st: dict) -> None:
    STATE.write_text(json.dumps(st, indent=2))


def _log(d: Path, text: str) -> None:
    with open(d / "log.md", "a") as f:
        f.write(text.rstrip() + "\n\n")


def _body(m: dict) -> str:
    """Message text plus the contents of any small text attachment."""
    parts = [(m.get("content") or "").strip()]
    for a in m.get("attachments") or []:
        name, size = a.get("filename", "file"), a.get("size", 0)
        if name.lower().endswith((".txt", ".md")) and size <= MAX_ATTACHMENT:
            r = requests.get(a["url"], timeout=15)
            r.raise_for_status()        # fail the poll: the cursor stays, retry next tick
            parts.append(f"[attached {name}]\n{r.content.decode('utf-8', 'replace').strip()}")
        else:
            parts.append(f"[attached {name}, {size} bytes: not downloaded]")
    return "\n\n".join(p for p in parts if p) or "(no text)"


def poll() -> dict:
    d, st = chat_dir(), _load()
    cursor, filed = st.get("cursor", "0"), []
    while True:
        res = discord.get_channel_messages(CHANNEL, after=cursor, limit=100)
        if not res["ok"]:
            return {"ok": False, "detail": res["detail"], "filed": filed}
        page = sorted(res["messages"], key=lambda m: int(m["id"]))
        for m in page:
            if (m.get("author") or {}).get("id") == ALEX_ID and m.get("type", 0) in (0, 19):
                ref = m.get("referenced_message") or {}
                quote = f"> replying to: {discord.message_text(ref)[:300]}\n\n" if ref else ""
                when = m.get("timestamp", "")[:16].replace("T", " ")
                (d / "new" / f"{m['id']}.md").write_text(f"Alex, {when} UTC\n\n{quote}{_body(m)}\n")
                filed.append(m["id"])
            cursor = st["cursor"] = m["id"]
            _save(st)
        if len(page) < 100:
            break
    waiting = sorted(p.stem for p in (d / "new").glob("*.md"))
    return {"ok": True, "filed": filed, "waiting": waiting, "queued": bool(waiting) and _queue_reply()}


def _queue_reply() -> bool:
    """One high-priority chat session, unless some session is already waiting to run."""
    from driver.scheduler import QueueItem, iso, load_queue, save_queue
    queue = load_queue()
    if any(i.handler == "gamedev_chat" or i.status == "in_progress" for i in queue):
        return False
    now = _now()
    queue.append(QueueItem(
        id=f"gamedev_chat_{now:%Y%m%d_%H%M%S}", parent_task="gamedev_chat", project="gamedev",
        handler="gamedev_chat", context={"gamedev": True, "timeout_sec": 1200},
        status="pending", priority="high", queued_at=iso(now)))
    save_queue(queue)
    return True


def _chunks(text: str) -> list[str]:
    out = []
    while len(text) > DISCORD_LIMIT:
        cut = max(text.rfind("\n\n", 0, DISCORD_LIMIT), text.rfind("\n", 0, DISCORD_LIMIT))
        if cut < DISCORD_LIMIT // 2:
            cut = text.rfind(" ", 0, DISCORD_LIMIT)
        if cut <= 0:
            cut = DISCORD_LIMIT
        out.append(text[:cut].rstrip())
        text = text[cut:].lstrip()
    return out + ([text] if text else [])


def _post(content: str, image: Path | None = None) -> dict:
    if image is None:
        return discord.post_message(CHANNEL, content=content)
    headers = {k: v for k, v in discord._headers(discord._token()).items() if k != "Content-Type"}
    with open(image, "rb") as f:
        r = requests.post(f"{discord.API_BASE}/channels/{discord.CHANNELS[CHANNEL]}/messages",
                          headers=headers, timeout=30, files={"files[0]": (image.name, f)},
                          data={"payload_json": json.dumps({"content": content, "allowed_mentions": {"parse": []}})})
    return {"ok": r.status_code in (200, 201), "detail": r.text[:200]}


def _safe_image(p: Path, box: Path) -> bool:
    """A real file inside the outbox: a symlink could point at anything on the Mac."""
    return (p.is_file() and not p.is_symlink() and p.resolve().parent == box.resolve()
            and p.stat().st_size <= MAX_IMAGE)


def settle(failed: bool = False) -> dict:
    d, st = chat_dir(), _load()
    if failed:
        return {"ok": True, "sent": [], "detail": "session failed: messages stay new, outbox waits"}
    answered = False
    for mid in st.get("shown", []):
        p = d / "new" / f"{mid}.md"
        if p.exists():
            _log(d, f"## {p.read_text().strip()}")
            p.unlink()
            answered = True
    st["shown"] = []
    _save(st)
    notes = _handoffs_out(d.parent)
    today = _now().strftime("%Y-%m-%d")
    openers = st.get("openers", {}).get(today, 0)
    sent, errors, held = [], [], 0
    box = d / "outbox"
    for f in sorted(box.glob("*.md")):
        if f.is_symlink() or not f.is_file():
            continue
        if len(sent) >= POSTS_PER_SETTLE or (not answered and openers >= OPENERS_PER_DAY):
            held += 1
            continue
        text = f.read_text().strip()
        image = next((p for e in IMAGE_EXT if _safe_image(p := f.with_suffix(e), box)), None)
        chunks = _chunks(text) or ([""] if image else [])
        ok = True
        for i, c in enumerate(chunks):
            r = _post(c, image if i == len(chunks) - 1 else None)
            if not r.get("ok"):
                errors.append(f"{f.name}: {r.get('detail')}")
                ok = False
                if i:       # part of it is out: keep only the rest for the retry
                    f.write_text("\n\n".join(chunks[i:]))
                break
        if not ok:
            break
        if chunks:
            _log(d, f"## Marlow, {_now():%Y-%m-%d %H:%M} UTC\n\n{text}" + (f"\n\n[attached {image.name}]" if image else ""))
            sent.append(f.name)
            if not answered:
                openers += 1
        stamp = _now().strftime("%Y%m%d-%H%M%S")
        for p in (f, image):
            if p:
                p.replace(d / "sent" / f"{stamp}-{p.name}")
    st["openers"] = {today: openers}
    _save(st)
    return {"ok": not errors, "sent": sent, "held_for_tomorrow": held, "handoffs": notes, "errors": errors}


def _handoffs_out(game: Path) -> int:
    """Deliver handoffs/<loop>-*.md from the game folder to the other loops."""
    from tools import handoff
    n, box = 0, game / "handoffs"
    for p in sorted(box.glob("*.md")) if box.is_dir() else []:
        to = p.name.split("-", 1)[0]
        if p.is_symlink() or not p.is_file() or to not in ("writer", "research"):
            continue
        first, _, rest = p.read_text().strip().partition("\n")
        res = handoff.add(to, first.lstrip("# ") or "from gamedev", rest.strip()[:handoff.MAX_CHARS] or "(empty)", "gamedev")
        if res["ok"]:
            (box / "sent").mkdir(exist_ok=True)
            p.replace(box / "sent" / p.name)
            n += 1
    return n


def _handoffs_in(game: Path) -> int:
    """Notes other loops left for gamedev land in handoffs/in/."""
    from tools import handoff
    notes = handoff.list_open("gamedev")
    box = game / "handoffs" / "in"
    box.mkdir(parents=True, exist_ok=True)
    for note in notes:
        (box / f"{note['id']}.md").write_text(note["text"] + "\n")
        handoff.done(note["id"], "gamedev")
    return len(notes)


def show() -> dict:
    """Record which messages the starting session can see; settle clears only those."""
    d, st = chat_dir(), _load()
    st["shown"] = sorted(p.stem for p in (d / "new").glob("*.md"))
    _save(st)
    return {"ok": True, "shown": st["shown"], "handoffs_in": _handoffs_in(d.parent)}


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("poll")
    sub.add_parser("show")
    sub.add_parser("settle").add_argument("--failed", action="store_true")
    a = ap.parse_args()
    out = poll() if a.cmd == "poll" else show() if a.cmd == "show" else settle(a.failed)
    print(json.dumps(out, ensure_ascii=False))
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main()
