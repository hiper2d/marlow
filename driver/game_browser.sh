#!/bin/bash
# A throwaway headless Chrome for the gamedev session: game_browser.sh start|stop GAME_DIR
#
# Chrome can't start inside Claude Code's Bash sandbox on macOS, so tick.sh starts it
# here, before the session, behind its own seatbelt profile: it can't read or write the
# home folder (except its profile in GAME_DIR/.browser) and can only talk to localhost,
# never to port 9222 (Alex's own debugging Chrome). The session drives it over CDP at
# http://127.0.0.1:9444 (see browser.mjs in the game folder).
set -euo pipefail
CMD="${1:-}"; GAME="$(cd "${2:?game dir}" && pwd -P)"
B="$GAME/.browser"; LOOP="${MARLOW_PROFILE:-gamedev}"; PIDFILE="$HOME/.marlow/$LOOP/browser.pid"; PORT=9444
if [ "$LOOP" = "poker" ]; then PORT=9445; fi   # both loops can run at the same time
stop() {
    if [ -f "$PIDFILE" ]; then
        pid="$(cat "$PIDFILE")"
        # Only ever stop the Chrome started here.
        if ps -o command= -p "$pid" 2>/dev/null | grep -qF -- "--user-data-dir=$B/profile"; then kill "$pid" 2>/dev/null || true; fi
        rm -f "$PIDFILE"
    fi
}
case "$CMD" in
stop) stop ;;
start)
    stop
    mkdir -p "$B/profile" "$B/t"
    PROFILE="(version 1)(allow default)
(deny file-read-data file-write* (subpath \"$HOME\"))
(allow file-read-data file-write* (subpath \"$B\"))
(deny network-outbound (remote ip))
(allow network-outbound (remote ip \"localhost:*\"))
(deny network-outbound (remote ip \"localhost:9222\"))"
    env -i HOME="$B" PATH=/usr/bin:/bin TMPDIR="$B/t" MAC_CHROMIUM_TMPDIR="$B/t" \
      /usr/bin/sandbox-exec -p "$PROFILE" \
      "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-sandbox \
      --disable-gpu --disable-breakpad --no-first-run --disable-background-networking --mute-audio \
      --use-mock-keychain --user-data-dir="$B/profile" --remote-debugging-port=$PORT about:blank \
      </dev/null >"$B/chrome.log" 2>&1 &
    echo $! > "$PIDFILE"
    for _ in $(seq 1 40); do
        curl -s -m 1 "http://127.0.0.1:$PORT/json/version" >/dev/null && { echo "browser up on $PORT"; exit 0; }
        sleep 0.25
    done
    echo "browser did not start; see $B/chrome.log" >&2; stop; exit 1 ;;
*) echo "usage: game_browser.sh start|stop GAME_DIR" >&2; exit 2 ;;
esac
