"""
gamedev_chat - the conversations about her two games, carried by the driver:
#marlow-corp (MARLOW_PROFILE=gamedev, the default) and #poker (MARLOW_PROFILE=poker
with MARLOW_GAME_DIR=~/projects/poker-marlow). Each has its own state, folder and queue.

The gamedev session is sandboxed and has no Discord token. So driver/tick.sh does
the talking, outside the session, and the session only reads and writes files in
the game folder ($MARLOW_GAME_DIR/chat/):

    chat/new/<msg_id>.md      messages from Alex she hasn't handled yet
    chat/images/<id>-<n>.png  pictures Alex attached
    chat/outbox/<name>.md     what she wants to say; <name>.png/.jpg is attached
    chat/state-request.md     her wish to change the mode, `improvement: reason`
    chat/log.md               the whole conversation, both sides
    chat/sent/                outbox files after delivery

    chat/visitors/<msg_id>.md messages from everyone else
    chat/visitors-log.md      what visitors said and what she answered

  poll     before a session: file new messages. No tag needed. Alex's queue a
           `gamedev_chat` session. Everyone else's queue a `gamedev_visitors` session,
           which has no shell and can only write chat/outbox/reply-<msg_id>.md: she can
           talk to visitors, but only Alex can steer the game (Alex, 2026-12-25).
  state    show or change her mode: active / improvement / slow / off (see set_state).
  mode     the state as tick.sh needs it.
  settle   after a session that finished: move the messages it was shown to the log,
           then post the outbox.

The channel is public since 2026-12-24 (Alex opened it: others may want to watch).
Nothing here
goes to the daily digest or the marlow repo: plot details stay behind spoiler bars
in the channel and out of everything else.

CLI: python tools/gamedev_chat.py poll | mode | show [--visitors] | settle [--failed]
     python tools/gamedev_chat.py state [active|improvement|slow|off --reason "..."]     (Alex or Simona)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("MARLOW_PROFILE", "gamedev")   # run by hand, the scheduler would use the old shared queue
import requests  # noqa: E402
from tools import discord  # noqa: E402

LOOP = "poker" if os.environ["MARLOW_PROFILE"] == "poker" else "gamedev"   # which of her two games
CHANNEL = {"gamedev": "marlow-corp", "poker": "poker"}[LOOP]
ALEX_ID = "215111151699099648"      # server owner; the only person who directs the game
STATE = REPO_ROOT / "tasks" / f"{LOOP}_chat_state.json"
MAX_ATTACHMENT = 60_000             # Discord turns a long paste into message.txt
DISCORD_LIMIT = 1900
POSTS_PER_SETTLE = 6                # per session; the rest goes out after the next one
VISITOR_SESSIONS_PER_DAY = 12       # sessions strangers can cause; one answers all that wait
VISITOR_MAX_WAITING = 20
VISITOR_MAX_CHARS = 1500
STATES = ("active", "improvement", "slow", "off")
HER_CHOICE = ("active", "improvement")   # she moves between these two by herself
SLOW_AFTER_DAYS = 7                 # Alex quiet this long: slow
SLOW_SESSION_EVERY_HOURS = 20       # slow = one work session a day
IMAGE_EXT = (".png", ".jpg", ".jpeg")
MAX_IMAGE = 8_000_000
PICTURES_IN = {b"\x89PNG\r\n\x1a\n": ".png", b"\xff\xd8\xff": ".jpg", b"GIF8": ".gif", b"RIFF": ".webp"}   # first bytes of what Alex may attach
MAX_PICTURE_IN = 15_000_000


def _now() -> datetime:
    return datetime.now(timezone.utc)


def chat_dir() -> Path:
    raw = os.environ.get("MARLOW_GAME_DIR")
    if not raw:
        raise SystemExit("MARLOW_GAME_DIR is not set (driver/agent.conf)")
    d = Path(raw).expanduser() / "chat"
    for sub in ("new", "visitors", "outbox", "sent"):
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


def _picture(d: Path, m: dict, n: int, a: dict) -> str | None:
    """Save a picture that Alex attached. Named by us, typed by its first bytes. None if it isn't one."""
    r = requests.get(a["url"], timeout=30)
    r.raise_for_status()                # fail the poll: the cursor stays, retry next tick
    ext = next((e for magic, e in PICTURES_IN.items() if r.content.startswith(magic)), None)
    if ext is None:
        return None
    box = d / "images"
    box.mkdir(exist_ok=True)
    (box / f"{m['id']}-{n}{ext}").write_bytes(r.content)
    return f"chat/images/{m['id']}-{n}{ext}"


def _body(d: Path, m: dict) -> str:
    """Message text plus small text attachments, and where the attached pictures were saved."""
    parts = [(m.get("content") or "").strip()]
    for n, a in enumerate(m.get("attachments") or [], 1):
        name, size = a.get("filename", "file"), a.get("size", 0)
        if name.lower().endswith((".txt", ".md")) and size <= MAX_ATTACHMENT:
            r = requests.get(a["url"], timeout=15)
            r.raise_for_status()        # fail the poll: the cursor stays, retry next tick
            parts.append(f"[attached {name}]\n{r.content.decode('utf-8', 'replace').strip()}")
        elif (a.get("content_type") or "").startswith("image/") and size <= MAX_PICTURE_IN and (saved := _picture(d, m, n, a)):
            parts.append(f"[attached picture, look at it with Read: {saved}]")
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
                (d / "new" / f"{m['id']}.md").write_text(f"Alex, {when} UTC\n\n{quote}{_body(d, m)}\n")
                filed.append(m["id"])
                st["last_alex_at"] = m.get("timestamp") or _now().isoformat()
            elif not (m.get("author") or {}).get("bot") and m.get("type", 0) in (0, 19):
                _file_visitor(d, m)
            cursor = st["cursor"] = m["id"]
            _save(st)
        if len(page) < 100:
            break
    _announce(st)       # a state change Discord refused last time
    _auto_slow(st)
    waiting = sorted(p.stem for p in (d / "new").glob("*.md"))
    visitors = sorted(p.stem for p in (d / "visitors").glob("*.md"))
    out = {"ok": True, "filed": filed, "waiting": waiting, "queued": bool(waiting) and _queue_reply(),
           "visitors": len(visitors), "queued_visitors": False}
    if visitors:
        today = _now().strftime("%Y-%m-%d")
        used = st.get("visitor_sessions", {}).get(today, 0)
        if used < VISITOR_SESSIONS_PER_DAY and _queue_reply("gamedev_visitors", "normal", 600):
            st["visitor_sessions"] = {today: used + 1}
            _save(st)
            out["queued_visitors"] = True
    return out


def _file_visitor(d: Path, m: dict) -> None:
    if len(list((d / "visitors").glob("*.md"))) >= VISITOR_MAX_WAITING:
        return
    a = m.get("author") or {}
    name = " ".join((a.get("global_name") or a.get("username") or "?").split())[:40]
    ref = m.get("referenced_message") or {}
    quote = f"> replying to: {discord.message_text(ref)[:300]}\n\n" if ref else ""
    when = m.get("timestamp", "")[:16].replace("T", " ")
    text = (m.get("content") or "").strip()[:VISITOR_MAX_CHARS] or "(no text)"
    text = "\n".join("  " + line for line in text.splitlines())   # indented: can't fake a header
    (d / "visitors" / f"{m['id']}.md").write_text(f"Visitor {name} (not Alex), {when} UTC\n\n{quote}{text}\n")


# ─── modes (Alex, 2026-12-25, redone 2026-12-26) ──────────────────────────────
#   active       builds features, all work sessions
#   improvement  makes what exists better, all work sessions
#   slow         improvement with one session a day
#   off          no work sessions; she still answers in the channel
# She chooses between active and improvement herself, at the end of a feature or of an
# improvement round. Slow comes from the clock after SLOW_AFTER_DAYS without a word from
# Alex, and only he ends it. He can set any mode, through her or through Simona (`state`
# below). Every change is announced in the channel and pings him.

def _state(st: dict) -> dict:
    return st.get("activity") or {"state": "active", "since": "2026-12-25T00:00:00+00:00", "reason": "", "by": "default"}


def _days_quiet(st: dict) -> int:
    last = st.setdefault("last_alex_at", _now().isoformat())
    return (_now() - datetime.fromisoformat(last)).days


def set_state(st: dict, new: str, by: str, reason: str) -> dict:
    """Change the mode, tell Alex, and queue a work session when she wakes up from slow or off."""
    old = _state(st)["state"]
    if new not in STATES:
        return {"ok": False, "detail": f"unknown state {new!r}"}
    if new == old:
        return {"ok": True, "detail": f"already {new}"}
    st["activity"] = {"state": new, "since": _now().isoformat(), "reason": reason, "by": by}
    if by != "Marlow":      # her own changes don't restart the clock for slow
        st["set_for_alex_at"] = _now().isoformat()
    st["announce"] = f"**{old} -> {new}.** {reason}".strip()
    _save(st)
    _announce(st)
    if new in HER_CHOICE and old not in HER_CHOICE:
        _queue_reply("gamedev_session", "normal", 2700)
    return {"ok": True, "detail": f"{old} -> {new}"}


def _announce(st: dict) -> None:
    """Post a pending state change. If Discord fails it stays pending for the next poll."""
    text = st.get("announce")
    if text and _post(f"<@{ALEX_ID}> {text}"[:DISCORD_LIMIT], ping=True).get("ok"):
        st["announce"] = None
        _save(st)
        _log(chat_dir(), f"## Marlow, {_now():%Y-%m-%d %H:%M} UTC\n\n{text}")


def _auto_slow(st: dict) -> None:
    cur = _state(st)
    last = st.setdefault("last_alex_at", _now().isoformat())
    since = max(datetime.fromisoformat(last), datetime.fromisoformat(st.get("set_for_alex_at") or last))
    if cur["state"] in HER_CHOICE and _now() - since >= timedelta(days=SLOW_AFTER_DAYS):
        set_state(st, "slow", "clock", f"I haven't heard from you in {SLOW_AFTER_DAYS} days, so I only improve "
                  "what we have, one session a day, until you're back. Tell me to go active when you want me to.")


def _apply_request(d: Path, st: dict, alex_wrote: bool) -> str | None:
    """chat/state-request.md, first line `<state>: <reason>`. Anything but a move between
    active and improvement needs a message from Alex in the session that asked for it."""
    f = d / "state-request.md"
    if f.is_symlink() or not f.is_file():
        return None
    new, _, reason = f.read_text().strip().partition(":")
    new, reason = new.strip().lower(), " ".join(reason.split())[:600]
    f.unlink()
    if not alex_wrote and not (new in HER_CHOICE and _state(st)["state"] in HER_CHOICE):
        return f"refused {new!r}: only Alex can ask for that"
    return set_state(st, new, "Alex, through Marlow" if alex_wrote else "Marlow", reason)["detail"]


def mode() -> dict:
    """What tick.sh needs: the state, days since Alex wrote, and whether a work session may run."""
    st = _load()
    cur = _state(st)
    last = st.get("last_slow_session")
    rested = not last or _now() - datetime.fromisoformat(last) >= timedelta(hours=SLOW_SESSION_EVERY_HOURS)
    run = cur["state"] in HER_CHOICE or (cur["state"] == "slow" and rested)
    return {"ok": True, "mode": cur["state"], "days_quiet": _days_quiet(st), "work": "yes" if run else "no", **cur}


def _queue_reply(handler: str = "gamedev_chat", priority: str = "high", timeout: int = 1200) -> bool:
    """One session of this kind, unless one is already waiting or something is mid-run."""
    from driver.scheduler import QueueItem, iso, load_queue, save_queue
    queue = load_queue()
    if any(i.handler == handler or i.status == "in_progress" for i in queue):
        return False
    now = _now()
    queue.append(QueueItem(
        id=f"{handler}_{now:%Y%m%d_%H%M%S}", parent_task=handler, project=LOOP,
        handler=handler, context={"gamedev": True, "timeout_sec": timeout},
        status="pending", priority=priority, queued_at=iso(now)))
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


def _post(content: str, image: Path | None = None, reply_to: str | None = None, ping: bool = False) -> dict:
    if ping:            # state changes notify Alex, and only him
        r = requests.post(f"{discord.API_BASE}/channels/{discord.CHANNELS[CHANNEL]}/messages",
                          headers=discord._headers(discord._token()), timeout=30,
                          json={"content": content, "allowed_mentions": {"users": [ALEX_ID]}})
        return {"ok": r.status_code in (200, 201), "detail": r.text[:200]}
    if image is None:
        return discord.post_message(CHANNEL, content=content, reply_to=reply_to)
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
    if st.get("shown_visitors") is not None:
        return _settle_visitors(d, st)
    alex_wrote = bool(st.get("shown"))
    for mid in st.get("shown", []):
        p = d / "new" / f"{mid}.md"
        if p.exists():
            _log(d, f"## {p.read_text().strip()}")
            p.unlink()
    st["shown"] = []
    _save(st)
    notes = _handoffs_out(d.parent)
    sent, errors, held = [], [], 0
    box = d / "outbox"
    for f in sorted(box.glob("*.md")):
        if f.is_symlink() or not f.is_file():
            continue
        if len(sent) >= POSTS_PER_SETTLE:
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
        stamp = _now().strftime("%Y%m%d-%H%M%S")
        for p in (f, image):
            if p:
                p.replace(d / "sent" / f"{stamp}-{p.name}")
    state = _apply_request(d, st, alex_wrote)
    return {"ok": not errors, "sent": sent, "held_for_next": held, "state": state, "handoffs": notes, "errors": errors}


def _settle_visitors(d: Path, st: dict) -> dict:
    """Post one threaded reply per visitor message she answered; log and clear the rest."""
    sent, errors = [], []
    for mid in st["shown_visitors"]:
        p, f = d / "visitors" / f"{mid}.md", d / "outbox" / f"reply-{mid}.md"
        if not p.exists():
            continue
        text = f.read_text().strip() if f.is_file() and not f.is_symlink() else ""
        if text:
            r = _post(text[:DISCORD_LIMIT], reply_to=mid)
            if not r.get("ok"):
                errors.append(f"{mid}: {r.get('detail')}")
                continue
            sent.append(f.name)
            f.replace(d / "sent" / f.name)
        with open(d / "visitors-log.md", "a") as log:
            log.write(f"## {p.read_text().strip()}\n\n" + (f"Marlow: {text}\n\n" if text else ""))
        p.unlink()
    st["shown_visitors"] = None
    _save(st)
    return {"ok": not errors, "sent": sent, "errors": errors}


def _handoffs_out(game: Path) -> int:
    """Deliver handoffs/<loop>-*.md from the game folder to the other loops."""
    from tools import handoff
    n, box = 0, game / "handoffs"
    for p in sorted(box.glob("*.md")) if box.is_dir() else []:
        to = p.name.split("-", 1)[0]
        if p.is_symlink() or not p.is_file() or to not in ("writer", "research"):
            continue
        first, _, rest = p.read_text().strip().partition("\n")
        res = handoff.add(to, first.lstrip("# ") or f"from {LOOP}", rest.strip()[:handoff.MAX_CHARS] or "(empty)", LOOP)
        if res["ok"]:
            (box / "sent").mkdir(exist_ok=True)
            p.replace(box / "sent" / p.name)
            n += 1
    return n


def _handoffs_in(game: Path) -> int:
    """Notes other loops left for gamedev land in handoffs/in/."""
    from tools import handoff
    notes = handoff.list_open(LOOP)
    box = game / "handoffs" / "in"
    box.mkdir(parents=True, exist_ok=True)
    for note in notes:
        (box / f"{note['id']}.md").write_text(note["text"] + "\n")
        handoff.done(note["id"], LOOP)
    return len(notes)


def show(visitors: bool = False, work: bool = False) -> dict:
    """Record which messages the starting session can see; settle clears only those."""
    d, st = chat_dir(), _load()
    if visitors:
        st["shown_visitors"] = sorted(p.stem for p in (d / "visitors").glob("*.md"))
        _save(st)
        return {"ok": True, "shown_visitors": st["shown_visitors"]}
    st["shown_visitors"] = None
    (d / "state-request.md").unlink(missing_ok=True)      # leftovers from a failed session
    if work:
        st["last_slow_session"] = _now().isoformat()
    st["shown"] = sorted(p.stem for p in (d / "new").glob("*.md"))
    _save(st)
    return {"ok": True, "shown": st["shown"], "handoffs_in": _handoffs_in(d.parent)}


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("poll")
    sub.add_parser("mode")
    sh = sub.add_parser("show")
    sh.add_argument("--visitors", action="store_true")
    sh.add_argument("--work", action="store_true")      # a work session is starting
    sp = sub.add_parser("state")
    sp.add_argument("to", nargs="?", choices=STATES)
    sp.add_argument("--reason", default="")
    sub.add_parser("settle").add_argument("--failed", action="store_true")
    a = ap.parse_args()
    out = (poll() if a.cmd == "poll" else mode() if a.cmd == "mode"
           else show(a.visitors, a.work) if a.cmd == "show"
           else _state(_load()) | {"ok": True} if a.cmd == "state" and not a.to
           else set_state(_load(), a.to, "Simona", a.reason) if a.cmd == "state" else settle(a.failed))
    print(json.dumps(out, ensure_ascii=False))
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main()
