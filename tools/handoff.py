"""
handoff - short notes between Marlow's loops.

research, writer and gamedev run as separate sessions, sometimes at the same time,
and each writes only its own files. A handoff is how one loop tells another
something: one small file per note, so two loops never edit the same file.

    memory/handoffs/<to>/<YYYY-MM-DD>-<from>-<slug>.md     open
    memory/handoffs/done/<to>/...                          handled

A session without a shell (explore) writes the file directly in the same format:
first line `# <title>`, then the text.

CLI:
    python tools/handoff.py add --to writer --title "..." --text "..."
    python tools/handoff.py list [--for writer]      (default: the current loop)
    python tools/handoff.py done --id <file stem>
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ROOT = REPO_ROOT / "memory" / "handoffs"
LOOPS = ("research", "writer", "gamedev", "poker")
MAX_CHARS = 2000


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:50].rstrip("-") or "note"


def add(to: str, title: str, text: str, sender: str | None = None) -> dict:
    sender = sender or os.environ.get("MARLOW_PROFILE") or "simona"
    title, text = " ".join(title.split()), text.strip()
    if to not in LOOPS:
        return {"ok": False, "detail": f"unknown loop {to!r}; use one of {LOOPS}"}
    if not title or not text:
        return {"ok": False, "detail": "title and text are both required"}
    if len(text) > MAX_CHARS:
        return {"ok": False, "detail": f"{len(text)} chars; keep a handoff under {MAX_CHARS}"}
    d = ROOT / to
    d.mkdir(parents=True, exist_ok=True)
    stem = f"{datetime.now(timezone.utc):%Y-%m-%d}-{sender}-{_slug(title)}"
    for n in range(1, 100):
        path = d / (f"{stem}.md" if n == 1 else f"{stem}-{n}.md")
        try:
            with open(path, "x") as f:      # "x": never overwrite another note
                f.write(f"# {title}\n\n{text}\n")
            return {"ok": True, "id": path.stem, "to": to}
        except FileExistsError:
            continue
    return {"ok": False, "detail": "too many notes with this title today"}


def list_open(loop: str) -> list[dict]:
    return [{"id": p.stem, "text": p.read_text().strip()} for p in sorted((ROOT / loop).glob("*.md"))]


def done(note_id: str, loop: str) -> dict:
    if "/" in note_id or note_id.startswith("."):
        return {"ok": False, "detail": "bad id"}
    src = ROOT / loop / f"{note_id}.md"
    if not src.exists():
        return {"ok": False, "detail": f"no open note {note_id} for {loop}"}
    dst = ROOT / "done" / loop / src.name
    dst.parent.mkdir(parents=True, exist_ok=True)
    src.replace(dst)
    return {"ok": True, "id": note_id}


def main() -> None:
    me = os.environ.get("MARLOW_PROFILE")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("--to", required=True, choices=LOOPS)
    a.add_argument("--title", required=True)
    a.add_argument("--text", required=True)
    for name in ("list", "done"):
        p = sub.add_parser(name)
        p.add_argument("--for", dest="loop", choices=LOOPS, default=me if me in LOOPS else None)
        if name == "done":
            p.add_argument("--id", required=True)
    args = ap.parse_args()
    if args.cmd == "add":
        out = add(args.to, args.title, args.text)
    elif not args.loop:
        out = {"ok": False, "detail": "no current loop; pass --for"}
    elif args.cmd == "list":
        out = {"ok": True, "open": list_open(args.loop)}
    else:
        out = done(args.id, args.loop)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main()
