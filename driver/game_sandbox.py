"""Print the Claude Code settings for a gamedev session (see tick.sh, step 6).

Usage: game_sandbox.py GAME_DIR SUBTASK_FILE RESULT_FILE [visitors]

With `visitors` (answering strangers in the channel) there is no shell and the only
thing it can write, besides the result, is chat/outbox/reply-*.md.

Two layers. Permission rules cover the file tools (dontAsk: whatever isn't allowed is
refused). The Bash sandbox covers shell commands, where permission rules can't see
what a script reads. It is a strong limit, not a perfect wall.
"""
import json
import os
import sys

game, subtask, result = sys.argv[1:4]
home = os.path.expanduser("~")


def rule(path: str) -> str:
    return "/" + path   # Claude Code: //abs/path is absolute


def tmp(path: str) -> list[str]:
    return [rule(path), rule(path.replace("/tmp/", "/private/tmp/", 1))]


# Glob and Grep are not listed: a bare allow would let them search the whole Mac.
# Inside the game folder (the working directory) they work without a rule.
allow = ["Bash", "Agent", f"Read({rule(game)}/**)", f"Edit({rule(game)}/**)"]
deny = ["WebSearch", "WebFetch"]
if sys.argv[4:] == ["visitors"]:
    allow = [f"Read({rule(game)}/**)", f"Edit({rule(game)}/chat/outbox/reply-*.md)"]
    deny += ["Bash", "Agent"]
allow += [f"Read({p})" for p in tmp(subtask)] + [f"Edit({p})" for p in tmp(result)]
print(json.dumps({
    "autoMemoryEnabled": False,
    "permissions": {
        "allow": allow,
        "deny": deny,
        "defaultMode": "dontAsk",
    },
    "sandbox": {
        "enabled": True,
        "failIfUnavailable": True,
        "autoAllowBashIfSandboxed": True,
        "allowUnsandboxedCommands": False,
        "filesystem": {"denyRead": [home], "allowRead": [game], "allowWrite": [game]},
        "credentials": {"envVars": [{"name": "CLAUDE_CODE_OAUTH_TOKEN", "mode": "deny"}]},
        "network": {"allowedDomains": ["registry.npmjs.org"], "allowLocalBinding": True},
    },
}, indent=1))
