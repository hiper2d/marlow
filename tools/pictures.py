"""
pictures - makes the pictures that Marlow orders from inside her sandbox.

Her gamedev session has no keys and no network. driver/tick.sh starts `serve` next to
the session (like the browser) and stops it afterwards. She writes an order, this
process makes the picture with Alex's keys and puts it into the game folder:

    art/orders/<name>.json    her order, removed once it is handled
        {"tool": "midjourney", "prompt": "... --ar 4:3 --v 8.2 --raw"}
        {"tool": "edit", "prompt": "Edit this photograph ...", "images": ["art/work/a.jpg"]}
    art/work/<name>-0..3.jpg  Midjourney's four pictures, and <name>-grid.jpg
    art/work/<name>.jpg       an edit (Nano Banana)
    art/work/<name>.json      what happened: status, cost, prompt, what is left today

LIMIT: LIMIT_USD per day (Alex, 2026-12-29), Alex's local day. The ledger is outside the
game folder, where the session can't write. The price is booked BEFORE the request and
only taken back when the request surely cost nothing.

What she writes is data, never trusted: names are checked, pictures are read only from
art/ and never through a link, nothing in art/work is overwritten, and answers and
errors never contain a key.

CLI: python tools/pictures.py serve | stop | spent
"""
from __future__ import annotations

import base64
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import requests

LIMIT_USD = 10.0
PRICE = {"midjourney": 0.12, "edit": 0.07}
PARALLEL = 4
MAX_PROMPT = 4000
MAX_IMAGES = 4
MAX_IMAGE_BYTES = 12_000_000
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,59}")
EVOLINK = os.environ.get("PICTURES_EVOLINK", "https://api.evolink.ai/v1")
GEMINI = os.environ.get("PICTURES_GEMINI", "https://generativelanguage.googleapis.com/v1beta/models/gemini-nano-banana-3:generateContent")
SIMONA = Path.home() / "projects" / "simona-ai-computer-operator"
KEYS = Path(os.environ.get("PICTURES_KEYS", SIMONA / ".env"))
SPENDING = Path(os.environ.get("PICTURES_SPENDING", SIMONA / "api-spending.csv"))
HOME = Path(os.environ.get("PICTURES_HOME", Path.home() / ".marlow" / "gamedev"))
LEDGER = HOME / "pictures.jsonl"
PIDFILE = HOME / "pictures.pid"
POLL_SECONDS = float(os.environ.get("PICTURES_POLL", "8"))
UA = {"User-Agent": "Mozilla/5.0"}      # evolink's file host refuses python's own

_lock = threading.Lock()


class Refused(Exception):
    """Nothing was sent, or it surely cost nothing. The message is for Marlow."""


class Failed(Exception):
    """It was sent and may have cost money."""


def key(name: str) -> str:
    for line in KEYS.read_text().splitlines():
        if line.startswith(name + "="):
            return line.split("=", 1)[1].strip().strip("'\"")
    raise Refused("the key is missing, tell Alex")


# ─── money ─────────────────────────────────────────────────────────────────

def _today() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def spent(day: str | None = None) -> float:
    if not LEDGER.exists():
        return 0.0
    rows = [json.loads(x) for x in LEDGER.read_text().splitlines() if x.strip()]
    return round(sum(r["usd"] for r in rows if r["day"] == (day or _today())), 4)


def _book(name: str, tool: str, usd: float, note: str, day: str) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    with open(LEDGER, "a") as f:
        f.write(json.dumps({"day": day, "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                            "name": name, "tool": tool, "usd": usd, "note": note}) + "\n")


def reserve(name: str, tool: str) -> str:
    with _lock:
        day, now = _today(), spent()
        if now + PRICE[tool] > LIMIT_USD + 1e-9:
            raise Refused(f"today's {LIMIT_USD:.0f} dollars are used up ({now:.2f} spent). Order again tomorrow")
        _book(name, tool, PRICE[tool], "ordered", day)
        return day


def refund(name: str, tool: str, day: str) -> None:
    with _lock:
        _book(name, tool, -PRICE[tool], "not charged", day)


def log_spending(name: str, tool: str) -> None:
    provider, model = ("evolink", "mj-v8.2") if tool == "midjourney" else ("gemini", "gemini-nano-banana-3")
    with _lock, open(SPENDING, "a") as f:
        f.write(f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ},{provider},{model},image,marlow-{name},{PRICE[tool]}\n")


# ─── files she can touch ───────────────────────────────────────────────────

class Folder:
    def __init__(self, game: Path):
        self.game = game.resolve()
        self.art = self.game / "art"
        self.orders, self.work = self.art / "orders", self.art / "work"

    def check(self) -> None:
        """The three folders are real ones, not links to somewhere else on the Mac."""
        for d in (self.art, self.orders, self.work):
            if d.is_symlink():
                raise Refused(f"{d.name} is a link")
            d.mkdir(exist_ok=True)

    def read(self, path: Path, limit: int) -> bytes:
        if path.is_symlink() or path.resolve() != path or self.art not in path.parents:
            raise Refused(f"{path.name}: only real files inside art/")
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, "rb") as f:
            data = f.read(limit + 1)
        if len(data) > limit:
            raise Refused(f"{path.name} is too large")
        return data

    def picture(self, rel: str) -> tuple[str, bytes]:
        try:
            data = self.read(self.game / os.path.normpath(str(rel)), MAX_IMAGE_BYTES)
        except OSError:
            raise Refused(f"can't read {str(rel)[:80]}") from None
        if data.startswith(b"\xff\xd8\xff"):
            return "image/jpeg", data
        if data.startswith(b"\x89PNG\r\n\x1a\n"):
            return "image/png", data
        raise Refused(f"{str(rel)[:80]} is neither a JPEG nor a PNG")

    def save(self, name: str, data: bytes) -> None:
        self.check()
        fd = os.open(self.work / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
        with os.fdopen(fd, "wb") as f:
            f.write(data)

    def taken(self, name: str) -> bool:
        return any(os.path.lexists(self.work / f"{name}{s}") for s in (".json", ".jpg", "-0.jpg", "-grid.jpg"))


# ─── the two tools ─────────────────────────────────────────────────────────

def _ffmpeg(args: list[str]) -> None:
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True, timeout=120, stdin=subprocess.DEVNULL)


def _sure_nothing_happened(status: int) -> bool:
    return 400 <= status < 500 and status != 408


def midjourney(prompt: str) -> dict[str, bytes]:
    head = {"Authorization": "Bearer " + key("EVO_K")}
    r = requests.post(f"{EVOLINK}/images/generations", headers=head, timeout=60, json={
        "model": "mj-v8.2", "prompt": prompt, "quality": "hd", "model_params": {"speed": "fast"}})
    if _sure_nothing_happened(r.status_code):
        raise Refused(f"Midjourney refused the order (HTTP {r.status_code}): {_reason(r)}")
    if not r.ok:
        raise Failed(f"HTTP {r.status_code} from Midjourney")
    task = json.loads(r.text, strict=False)["id"]
    d: dict = {}
    for _ in range(45):
        time.sleep(POLL_SECONDS)
        try:
            p = requests.get(f"{EVOLINK}/tasks/{task}", headers=head, timeout=60)
            d = json.loads(p.text, strict=False) if p.ok else {}
        except (requests.RequestException, ValueError):
            continue
        if d.get("status") in ("completed", "failed"):
            break
    if d.get("status") == "failed":         # evolink gives the money back
        raise Refused(f"Midjourney failed: {json.dumps(d.get('error'))[:300]}")
    if d.get("status") != "completed":
        raise Failed(f"no answer in time (task {task})")
    out: dict[str, bytes] = {}
    with tempfile.TemporaryDirectory() as t:
        files = []
        for i, url in enumerate((d.get("results") or [])[:4]):
            got = requests.get(url, headers=UA, timeout=120)
            got.raise_for_status()
            src, dst = Path(t) / f"{i}.src", Path(t) / f"{i}.jpg"
            src.write_bytes(got.content)
            _ffmpeg(["-i", str(src), "-frames:v", "1", "-q:v", "2", str(dst)])
            files.append(dst)
            out[f"-{i}.jpg"] = dst.read_bytes()
        if len(files) == 4:
            grid = Path(t) / "grid.jpg"
            _ffmpeg([a for f in files for a in ("-i", str(f))] + ["-filter_complex",
                    "[0]scale=800:-2[a];[1]scale=800:-2[b];[2]scale=800:-2[c];[3]scale=800:-2[d];"
                    "[a][b]hstack[t];[c][d]hstack[u];[t][u]vstack", "-frames:v", "1", str(grid)])
            out["-grid.jpg"] = grid.read_bytes()
    if not out:
        raise Failed("Midjourney sent no pictures")
    return out


def edit(prompt: str, images: list[tuple[str, bytes]]) -> dict[str, bytes]:
    parts: list[dict] = [{"text": prompt}]
    parts += [{"inline_data": {"mime_type": m, "data": base64.b64encode(b).decode()}} for m, b in images]
    r = requests.post(GEMINI, headers={"x-goog-api-key": key("GOOGLE_K")}, timeout=240, json={
        "contents": [{"parts": parts}],
        "generationConfig": {"responseModalities": ["TEXT", "IMAGE"],
                             "imageConfig": {"aspectRatio": "4:3", "imageSize": "2K"}}})
    if _sure_nothing_happened(r.status_code):
        raise Refused(f"Nano Banana refused the order (HTTP {r.status_code}): {_reason(r)}")
    if not r.ok:
        raise Failed(f"HTTP {r.status_code} from Nano Banana")
    d = r.json()
    said = []
    for c in d.get("candidates") or []:
        for p in (c.get("content") or {}).get("parts") or []:
            inline = p.get("inlineData") or p.get("inline_data")
            if inline and not p.get("thought"):
                with tempfile.TemporaryDirectory() as t:
                    src, dst = Path(t) / "src", Path(t) / "out.jpg"
                    src.write_bytes(base64.b64decode(inline["data"]))
                    if src.read_bytes()[:3] == b"\xff\xd8\xff":
                        return {".jpg": src.read_bytes()}       # already a JPEG: no second loss
                    _ffmpeg(["-i", str(src), "-frames:v", "1", "-q:v", "2", str(dst)])
                    return {".jpg": dst.read_bytes()}
            if p.get("text"):
                said.append(p["text"])
        if c.get("finishReason"):
            said.append(c["finishReason"])
    raise Failed("no picture came back: " + (" ".join(said) or json.dumps(d.get("promptFeedback") or {}))[:300])


def _reason(r: requests.Response) -> str:
    try:
        e = r.json().get("error")
        text = e.get("message") if isinstance(e, dict) else e
    except (ValueError, AttributeError):
        text = ""
    return _clean(str(text or "no reason given"))


def _clean(text: str) -> str:
    """No key ever reaches her folder, not even inside somebody's error message."""
    for name in ("EVO_K", "GOOGLE_K"):
        try:
            text = text.replace(key(name), "[key]")
        except (Refused, OSError):
            pass
    return text[:400]


# ─── orders ────────────────────────────────────────────────────────────────

def parse(folder: Folder, path: Path) -> tuple[str, str, list[tuple[str, bytes]]]:
    try:
        o = json.loads(folder.read(path, 20_000))
    except (OSError, ValueError):
        raise Refused("the order isn't readable JSON") from None
    if not isinstance(o, dict) or o.get("tool") not in PRICE:
        raise Refused('"tool" has to be "midjourney" or "edit"')
    prompt = o.get("prompt")
    if not isinstance(prompt, str) or not prompt.strip() or len(prompt) > MAX_PROMPT:
        raise Refused(f'"prompt" has to be text of at most {MAX_PROMPT} characters')
    images = o.get("images") or []
    if o["tool"] == "midjourney" and images:
        raise Refused('Midjourney takes no "images" here. Use "edit"')
    if o["tool"] == "edit" and not (isinstance(images, list) and 1 <= len(images) <= MAX_IMAGES):
        raise Refused(f'an edit needs 1 to {MAX_IMAGES} "images"')
    return o["tool"], prompt.strip(), [folder.picture(i) for i in images]


def handle(folder: Folder, name: str, path: Path) -> dict:
    report: dict = {"name": name, "status": "failed", "cost": 0}
    try:
        tool, prompt, images = parse(folder, path)
        report |= {"tool": tool, "prompt": prompt}
        day = reserve(name, tool)
        report["cost"] = PRICE[tool]
        try:
            files = midjourney(prompt) if tool == "midjourney" else edit(prompt, images)
        except Refused:
            refund(name, tool, day)
            report["cost"] = 0
            raise
        log_spending(name, tool)
        for suffix, data in files.items():
            folder.save(name + suffix, data)
        report |= {"status": "done", "files": [f"art/work/{name}{s}" for s in files]}
    except Refused as e:
        report["error"] = _clean(str(e))
    except Exception as e:      # one bad order must not stop the others
        report["error"] = _clean(f"{type(e).__name__}: {e}")
        if report["cost"]:
            log_spending(name + "-failed", report["tool"])
    report["left_today"] = round(LIMIT_USD - spent(), 2)
    try:
        folder.save(f"{name}.json", (json.dumps(report, indent=1, ensure_ascii=False) + "\n").encode())
    except (OSError, Refused) as e:
        print(f"{name}: no report written ({type(e).__name__})", flush=True)
    print(f"{name}: {report['status']} {report.get('error', '')} (${report['cost']}, left {report['left_today']})", flush=True)
    return report


def serve(game: Path) -> None:
    folder = Folder(game)
    folder.check()
    stop = threading.Event()
    for s in (signal.SIGTERM, signal.SIGINT):
        signal.signal(s, lambda *_: stop.set())
    HOME.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))
    print(f"pictures: ready, ${LIMIT_USD - spent():.2f} left today", flush=True)
    seen: set[str] = set()
    with ThreadPoolExecutor(PARALLEL) as pool:      # leaving waits for pictures already ordered
        while not stop.is_set():
            try:
                folder.check()
                found = sorted(folder.orders.glob("*.json"))
            except (OSError, Refused) as e:
                print(f"pictures: {e}", flush=True)
                break
            for path in found:
                try:
                    if time.time() - path.lstat().st_mtime < 1:
                        continue        # still being written
                    name = path.stem
                    taking = path.with_suffix(".taken")
                    path.rename(taking)     # taken once, also if this process dies halfway
                except OSError:
                    continue
                if not NAME.fullmatch(name) or name in seen or folder.taken(name):
                    print(f"refused order name {name[:60]!r}", flush=True)
                    try:
                        folder.save(f"refused-{int(time.time() * 1000)}.json", json.dumps(
                            {"name": name[:80], "status": "failed", "cost": 0,
                             "error": "names are lowercase letters, digits and dashes, and each can be used once"}).encode())
                        taking.unlink(missing_ok=True)
                    except (OSError, Refused):
                        pass
                    continue
                seen.add(name)

                def run(n=name, p=taking):
                    try:
                        handle(folder, n, p)
                    finally:
                        p.unlink(missing_ok=True)
                pool.submit(run)
            stop.wait(1)
    PIDFILE.unlink(missing_ok=True)


def stop() -> None:
    """Take no new orders, wait up to six minutes for the ones already paid for."""
    try:
        pid = int(PIDFILE.read_text())
    except (OSError, ValueError):
        return
    def running() -> bool:      # a finished process nobody has collected yet shows as <defunct>
        cmd = subprocess.run(["ps", "-o", "command=", "-p", str(pid)], capture_output=True, text=True).stdout
        return "pictures.py serve" in cmd   # only ever stop the one started here
    if running():
        os.kill(pid, signal.SIGTERM)
    for _ in range(720):
        if not running():
            break
        time.sleep(0.5)


if __name__ == "__main__":
    what = sys.argv[1:] or [""]
    if what == ["serve"]:
        serve(Path(os.environ["MARLOW_GAME_DIR"]).expanduser())
    elif what == ["stop"]:
        stop()
    elif what == ["spent"]:
        print(f"${spent():.2f} of ${LIMIT_USD:.2f} today")
    else:
        sys.exit("usage: pictures.py serve | stop | spent")
