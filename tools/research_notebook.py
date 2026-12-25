"""
research_notebook - keeps memory/notebook-research.md bounded, by code.

"Following" is rewritten in place by the research loop. "Entries" is newest first
and works as a FIFO: past the cap, the oldest entries move verbatim to
notebook-research-archive.md. Run once a day by driver/tick.sh, outside a session.

CLI: python tools/research_notebook.py bound
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

MEMORY = Path(__file__).resolve().parent.parent / "memory"
NOTEBOOK = MEMORY / "notebook-research.md"
ARCHIVE = MEMORY / "notebook-research-archive.md"
CAP_BYTES = 25_000
KEEP_MIN = 3    # never archive the newest entries


def bound(cap: int = CAP_BYTES) -> dict:
    text = NOTEBOOK.read_text()
    head, sep, body = text.partition("\n## Entries\n")
    if not sep:
        return {"ok": False, "detail": "no '## Entries' heading"}
    parts = re.split(r"(?m)^(?=### )", body)
    intro, entries = parts[0], parts[1:]
    moved: list[str] = []
    while len(entries) > KEEP_MIN and len((head + sep + intro + "".join(entries)).encode()) > cap:
        moved.insert(0, entries.pop())
    if moved:
        with open(ARCHIVE, "a") as f:       # archive first: a crash duplicates, never loses
            f.write("".join(m.rstrip("\n") + "\n\n" for m in moved))
        NOTEBOOK.write_text(head + sep + intro + "".join(entries))
    size = len(NOTEBOOK.read_bytes())
    return {"ok": True, "moved": len(moved), "bytes": size, "over_cap": size > cap}


if __name__ == "__main__":
    out = bound()
    print(json.dumps(out))
    sys.exit(0 if out["ok"] else 1)
