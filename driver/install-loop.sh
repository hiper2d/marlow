#!/bin/bash
# Install one of Marlow's extra loops as a launchd agent: com.marlow-<loop>.tick.
#   bash driver/install-loop.sh research
#   bash driver/install-loop.sh poker       (the same)
#   bash driver/install-loop.sh gamedev     (first install is paused; rm ~/.marlow/gamedev/pause to start)
#
# Environment comes from the writer's plist (com.marlow.tick). gamedev gets only PATH
# and the Claude token: its sessions must not see any other key. Values are never printed.
# Idempotent. Remove: launchctl bootout gui/$(id -u)/com.marlow-<loop>.tick, delete the plist.
set -euo pipefail
LOOP="${1:-}"
case "$LOOP" in research|gamedev|poker) ;; *) echo "usage: install-loop.sh research|gamedev|poker" >&2; exit 2 ;; esac
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LABEL="com.marlow-${LOOP}.tick"
AGENTS="$HOME/Library/LaunchAgents"
mkdir -p "$HOME/.marlow/$LOOP"
if [ "$LOOP" != "research" ] && [ ! -f "$AGENTS/$LABEL.plist" ]; then touch "$HOME/.marlow/$LOOP/pause"; fi
/usr/bin/python3 - "$LOOP" "$AGENTS" "$REPO_ROOT" "$HOME" <<'PYEOF'
import os, plistlib, sys
loop, agents, repo, home = sys.argv[1:]
with open(f"{agents}/com.marlow.tick.plist", "rb") as f:
    env = dict(plistlib.load(f)["EnvironmentVariables"])
if loop in ("gamedev", "poker"):
    env = {k: env[k] for k in ("PATH", "CLAUDE_CODE_OAUTH_TOKEN") if k in env}
log = f"{home}/.marlow/{loop}/log"
path = f"{agents}/com.marlow-{loop}.tick.plist"
fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
with os.fdopen(fd, "wb") as f:
    plistlib.dump({"Label": f"com.marlow-{loop}.tick",
                   "ProgramArguments": ["/bin/bash", f"{repo}/driver/tick.sh", loop],
                   "StartInterval": 1200, "RunAtLoad": False,
                   "StandardOutPath": log, "StandardErrorPath": log,
                   "EnvironmentVariables": env}, f)
os.chmod(path, 0o600)
print(f"{path}: {len(env)} environment variables")
PYEOF
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$AGENTS/$LABEL.plist"
if [ -f "$HOME/.marlow/$LOOP/pause" ]; then echo "installed $LABEL (paused)"; else echo "installed $LABEL"; fi
