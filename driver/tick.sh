#!/bin/bash
# Marlow tick driver. Cron entry point. Runs every 20 min.
#
# Flow:
#   1. Killswitch check (~/.marlow/stop)
#   2. Pause check (~/.marlow/pause)
#   3. Daily operational self-audit (out-of-session, monitor_self)
#   4. Acquire lock (/tmp/marlow.lock)
#   5. Pick next subtask via scheduler.py
#   6. Invoke Claude Code session (Marlow) to execute the named handler
#   7. Record outcome via scheduler.py complete
#   8. Release lock

set -euo pipefail

# Cron has a stripped-down environment — explicitly add common bin dirs so
# `claude` and `uv` resolve.
export PATH="$HOME/.local/bin:/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Profile. "" = legacy single-loop (pre-split, byte-identical behavior).
# "writer"/"ops" = one of the two split loops: own queue/lock/temp/heartbeat,
# its identity appended to the session, MARLOW_PROFILE exported so scheduler.py
# scopes state + task set. Each split loop must be fully independent so a wedged
# writer tick can't block the ops loop.
PROFILE="${1:-}"
if [ -n "$PROFILE" ]; then
    export MARLOW_PROFILE="$PROFILE"
    SUFFIX="-$PROFILE"
    MARLOW_DIR="$HOME/.marlow/$PROFILE"
    IDENTITY_FILE="$REPO_ROOT/profiles/$PROFILE/IDENTITY.md"
else
    SUFFIX=""
    MARLOW_DIR="$HOME/.marlow"
    IDENTITY_FILE=""
fi

# Agent + model switchboard (driver/agent.conf). Resolved here, before any queue
# work, so a misconfigured backend fails fast without consuming a subtask.
#   - Pins the model explicitly so ticks IGNORE the global Claude Code default:
#     flipping the interactive default (e.g. to Fable) no longer drags autonomous
#     ticks onto that model and burns quota.
#   - Two tiers: writer/legacy -> heavy, ops -> light (cheap model for mechanical
#     work). Var name is MARLOW_MODEL_<TIER>_<AGENT>, resolved by indirection.
AGENT_CONF="$REPO_ROOT/driver/agent.conf"
[ -f "$AGENT_CONF" ] && source "$AGENT_CONF"
MARLOW_AGENT="${MARLOW_AGENT:-claude}"

case "$PROFILE" in
    ops)     MARLOW_TIER="light" ;;
    gamedev|poker) MARLOW_TIER="gamedev" ;;
    *)       MARLOW_TIER="heavy" ;;   # writer, research + legacy no-profile
esac

# The two game loops share everything below: same sandbox, same chat carrier, but another
# folder, channel, branch and browser port (Alex, 2026-12-29: poker too).
IS_GAME=0; GAME_BRANCH="main"
case "$PROFILE" in
    gamedev) IS_GAME=1 ;;
    poker)   IS_GAME=1; GAME_BRANCH="develop"; export MARLOW_GAME_DIR="$MARLOW_POKER_DIR" ;;
esac

# Respect an explicit MARLOW_MODEL override (handy for one-off debugging);
# otherwise resolve from the tier/agent matrix, with a hard fallback so a
# missing/incomplete agent.conf can never crash the loop.
if [ -z "${MARLOW_MODEL:-}" ]; then
    _model_var="MARLOW_MODEL_$(echo "${MARLOW_TIER}_${MARLOW_AGENT}" | tr '[:lower:]' '[:upper:]')"
    MARLOW_MODEL="${!_model_var:-}"
    if [ -z "$MARLOW_MODEL" ]; then
        case "$MARLOW_TIER" in
            light) MARLOW_MODEL="claude-sonnet-5" ;;
            *)     MARLOW_MODEL="claude-opus-4-8" ;;
        esac
    fi
fi

# Only the Claude backend is operational. Refuse any other backend up front so a
# deliberate-but-premature flip (e.g. to codex before it's wired) does not pick,
# stage, then fail a subtask. Queue is untouched. See agent.conf wiring notes.
if [ "$MARLOW_AGENT" != "claude" ]; then
    # log() is defined further down; use echo directly for this early exit.
    echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] FATAL: MARLOW_AGENT='$MARLOW_AGENT' is not operational yet (only 'claude' works; codex needs a subscription + a Codex-shaped cost parser in tools/cost.py). Not ticking; queue untouched."
    exit 0
fi

LOCK_FILE="/tmp/marlow${SUFFIX}.lock"
LOCK_SKIPS="/tmp/marlow${SUFFIX}.lock.skips"   # consecutive blocked-tick counter (staleness signal, not time)
MAX_LOCK_SKIPS=3                       # force-break the lock after this many blocked AWAKE ticks
SUBTASK_FILE="/tmp/marlow${SUFFIX}-subtask.json"
RESULT_FILE="/tmp/marlow${SUFFIX}-tick-result.json"
STREAM_FILE="/tmp/marlow${SUFFIX}-tick-stream.jsonl"
KILLSWITCH="$HOME/.marlow/stop"   # killswitch + pause are GLOBAL (one stop halts both loops)
PAUSE="$HOME/.marlow/pause"
SESSIONS_LOG="$MARLOW_DIR/sessions.log"
LOCK_BREAK_LOG="$MARLOW_DIR/lock_breaks.log"   # append-only record of auto-recovered stale/wedged locks
SESSION_LIMIT_LOG="$MARLOW_DIR/session_limits.log"   # append-only record of Claude-quota throttle re-queues
HEARTBEAT_LOG="$MARLOW_DIR/heartbeat.log"   # one ISO ts per tick the driver actually ran — the loop's proof-of-liveness
TICK_TIMEOUT_SEC=300
OWNS_LOCK=0   # flips to 1 once THIS tick acquires the lock, so cleanup only frees its own

mkdir -p "$MARLOW_DIR"

log() {
    echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*"
}

# Wall-clock timeout wrapper. macOS doesn't ship GNU `timeout` by default;
# fall back to gtimeout (brew coreutils), then to Perl's alarm builtin
# which is universally available on macOS and Linux.
run_with_timeout() {
    local seconds=$1; shift
    if command -v timeout >/dev/null 2>&1; then
        timeout "$seconds" "$@"
    elif command -v gtimeout >/dev/null 2>&1; then
        gtimeout "$seconds" "$@"
    else
        perl -e 'use POSIX qw(SIGTERM); my $pid = fork; if ($pid == 0) { exec @ARGV[1..$#ARGV] or exit 127; } eval { local $SIG{ALRM} = sub { kill SIGTERM, $pid; die "timeout\n"; }; alarm $ARGV[0]; waitpid $pid, 0; alarm 0; }; exit ($@ eq "timeout\n" ? 124 : ($? >> 8));' "$seconds" "$@"
    fi
}

cleanup() {
    rm -f "$SUBTASK_FILE" "$RESULT_FILE" "$STREAM_FILE"
    # Only release the lock if WE acquired it. A tick that skipped because the
    # lock was held by a live holder must never delete that holder's lock.
    if [ "$OWNS_LOCK" = "1" ]; then
        rm -f "$LOCK_FILE" "$LOCK_SKIPS"
    fi
}
trap cleanup EXIT

# 1. Killswitch
if [ -f "$KILLSWITCH" ]; then
    log "killswitch present, exiting"
    exit 0
fi

# 2. Pause
if [ -f "$PAUSE" ] || [ -f "$MARLOW_DIR/pause" ]; then   # global pause, or this loop only (~/.marlow/<profile>/pause)
    log "paused, skipping tick"
    exit 0
fi

# Heartbeat — record that the driver actually fired THIS tick. Placed after the
# killswitch/pause gates (an intentionally-stopped loop should NOT heartbeat, so
# overdue ticks during a stop/pause read as expected dormancy) but before the
# lock and scheduler, so even a "nothing to do" or lock-skipped tick still proves
# the loop was alive. monitor_self reads this log to tell "this tick silently
# stopped firing" (driver alive, tick skipped) from "the whole loop was dormant"
# (laptop asleep/offline — no heartbeats in the window). Trimmed to bound growth.
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$HEARTBEAT_LOG"
tail -n 2000 "$HEARTBEAT_LOG" > "$HEARTBEAT_LOG.tmp" 2>/dev/null && mv "$HEARTBEAT_LOG.tmp" "$HEARTBEAT_LOG" || true

# 3. Daily operational self-audit — runs OUTSIDE Marlow's session so a broken
#    session or a missed scheduler pick can't suppress it, and BEFORE the lock so
#    a stuck previous tick can't either. Rate-limited to once per UTC day; the
#    handler does its own deterministic Telegram escalation, and its daily "all
#    green" digest line doubles as the audit's proof-of-life.
SELF_AUDIT_STAMP="$MARLOW_DIR/last_self_audit"
TODAY="$(date -u +%Y-%m-%d)"
if [ "$(cat "$SELF_AUDIT_STAMP" 2>/dev/null || echo '')" != "$TODAY" ]; then
    cd "$REPO_ROOT"
    log "running operational self-audit (out-of-session)"
    if run_with_timeout 120 uv run python handlers/monitor_self.py report >/dev/null 2>>"$SESSIONS_LOG"; then
        echo "$TODAY" > "$SELF_AUDIT_STAMP"
        log "self-audit complete"
    else
        log "WARNING: self-audit failed — see $SESSIONS_LOG"
    fi
fi

# 3b. Source-list proposals (research only, once per UTC day). The explore tick has
#     no shell, so it can only PROPOSE source changes (projects/research/feeds/
#     proposals.yaml). tools/sources.py validates and applies them here, out of
#     session: public http(s) hosts only, the feed must parse, cap 15. Every
#     outcome goes to projects/research/feeds/sources-log.md.
if [ "$PROFILE" = "research" ]; then
    SOURCES_STAMP="$MARLOW_DIR/last_sources_apply"
    if [ "$(cat "$SOURCES_STAMP" 2>/dev/null || echo '')" != "$TODAY" ]; then
        cd "$REPO_ROOT"
        if out=$(run_with_timeout 120 uv run python tools/sources.py apply 2>>"$SESSIONS_LOG"); then
            echo "$TODAY" > "$SOURCES_STAMP"
            log "source proposals: $out"
        else
            log "WARNING: sources.py apply failed - see $SESSIONS_LOG"
        fi
        uv run python tools/research_notebook.py bound >>"$SESSIONS_LOG" 2>&1 || log "WARNING: research notebook bound failed"
    fi
fi

# 4. Lock — staleness-aware, no wall-clock (sleep makes elapsed time lie).
# If the lock is held, decide whether the holder is alive (skip) or wedged
# (break it) from two signals:
#   fast path — PID check: the recorded holder process is plainly gone -> break.
#   slow path — skip counter: holder looks alive but has blocked MAX_LOCK_SKIPS
#               consecutive AWAKE ticks -> force-break. The counter only advances
#               when a tick actually fires, so an overnight sleep never inflates
#               it, and a holder that's merely paused gets a grace window to
#               resume and clean up before we break its lock.
if [ -f "$LOCK_FILE" ]; then
    holder_pid="$(cat "$LOCK_FILE" 2>/dev/null || echo '')"
    if [ -n "$holder_pid" ] && ! kill -0 "$holder_pid" 2>/dev/null; then
        # Fast path: the recorded holder process is dead. Stale lock -> break it.
        log "lock held by dead PID $holder_pid — breaking stale lock"
        echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) stale-lock-break: holder PID $holder_pid was dead" >> "$LOCK_BREAK_LOG"
        rm -f "$LOCK_FILE" "$LOCK_SKIPS"
    else
        # Holder looks alive (or PID unreadable): count this blocked attempt.
        skips="$(cat "$LOCK_SKIPS" 2>/dev/null || echo 0)"
        case "$skips" in ''|*[!0-9]*) skips=0 ;; esac
        skips=$((skips + 1))
        if [ "$skips" -ge "$MAX_LOCK_SKIPS" ]; then
            log "lock blocked $skips consecutive ticks (holder PID ${holder_pid:-?}) — force-breaking wedged lock"
            echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) force-lock-break: blocked $skips ticks, holder PID ${holder_pid:-?}" >> "$LOCK_BREAK_LOG"
            rm -f "$LOCK_FILE" "$LOCK_SKIPS"
        else
            echo "$skips" > "$LOCK_SKIPS"
            log "previous tick still running (lock held, skip $skips/$MAX_LOCK_SKIPS), exiting"
            exit 0
        fi
    fi
fi
# Acquire: claim the lock, reset the skip counter, mark ownership.
echo $$ > "$LOCK_FILE"
rm -f "$LOCK_SKIPS"
OWNS_LOCK=1

# 4b. Gamedev: carry the Discord conversation. The session has no token, so the
#     driver files Alex's new messages into the game folder here and posts her
#     outbox after the session (step 7). A new message queues a chat session.
cd "$REPO_ROOT"
if [ "$IS_GAME" = "1" ]; then
    : "${MARLOW_GAME_DIR:?MARLOW_GAME_DIR is not set in driver/agent.conf}"
    mkdir -p "$MARLOW_GAME_DIR"
    chat_out=$(uv run python tools/gamedev_chat.py poll 2>>"$SESSIONS_LOG") || log "WARNING: gamedev chat poll failed: $chat_out"
fi

# 5. Pick next subtask
SUBTASK_JSON=$(uv run python driver/scheduler.py pick 2>&1) || {
    rc=$?
    if [ $rc -eq 1 ]; then
        log "nothing to do"
        exit 0
    fi
    log "scheduler error (exit $rc): $SUBTASK_JSON"
    exit $rc
}

SUBTASK_ID=$(echo "$SUBTASK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
SUBTASK_HANDLER=$(echo "$SUBTASK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin)['handler'])")
# Per-handler timeout. Heavy ticks (draft_article, grade_memory) declare a larger
# timeout_sec in their task context; everything else uses the 300s default. Keep
# values < the launchd interval (1200s) so a long tick releases the lock before
# the next fire — we use 900s.
SUBTASK_TIMEOUT=$(echo "$SUBTASK_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin).get('context',{}).get('timeout_sec') or '')" 2>/dev/null || echo '')
TICK_TIMEOUT="${SUBTASK_TIMEOUT:-$TICK_TIMEOUT_SEC}"
# Web mode (2026-11-07): a subtask with context.web: true (the writer's explore
# tick) is the ONLY session that gets WebSearch/WebFetch, and it runs sandboxed:
# no Bash, project settings not loaded, writes scoped to her notes. See step 6.
SUBTASK_WEB=$(echo "$SUBTASK_JSON" | python3 -c "import json,sys; print('1' if json.load(sys.stdin).get('context',{}).get('web') else '0')" 2>/dev/null || echo 0)
export MARLOW_SUBTASK_ID="$SUBTASK_ID" MARLOW_SUBTASK_HANDLER="$SUBTASK_HANDLER" MARLOW_WEB_MODE="$SUBTASK_WEB"
log "picked subtask: $SUBTASK_ID (handler: $SUBTASK_HANDLER, timeout ${TICK_TIMEOUT}s)"

# Gamedev activity state (active / slow / off, tools/gamedev_chat.py): in slow one
# work session a day runs, in off none. Chat and visitor sessions always run.
GAME_MODE="active 0 yes"
if [ "$IS_GAME" = "1" ]; then
    GAME_MODE=$(uv run python tools/gamedev_chat.py mode 2>>"$SESSIONS_LOG" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['mode'], d['days_quiet'], d['work'])") || GAME_MODE="active 0 yes"
fi
read -r GAME_STATE GAME_QUIET GAME_WORK <<< "$GAME_MODE"
if [ "$SUBTASK_HANDLER" = "gamedev_session" ] && [ "$GAME_WORK" = "no" ]; then
    uv run python driver/scheduler.py complete "$SUBTASK_ID" done --result "skipped: state $GAME_STATE"
    log "gamedev: work session skipped, state is $GAME_STATE"
    exit 0
fi

# Stage subtask for the session to read.
echo "$SUBTASK_JSON" > "$SUBTASK_FILE"
rm -f "$RESULT_FILE"

# 6. Invoke Claude Code (Marlow's session)
PROMPT="A subtask is queued for you in $SUBTASK_FILE. Read it, execute the named handler per your operating contract (CLAUDE.md plus your appended profile), write any outputs to the appropriate project directory, then write your outcome JSON to $RESULT_FILE before exiting."

# Per-profile identity. The repo-root CLAUDE.md is the shared, identity-neutral
# contract (auto-loaded by every session). When a profile is active we append
# its IDENTITY.md so writer gets the full persona and ops gets the lean faceless
# prompt. Legacy (no profile) appends nothing — CLAUDE.md alone, as before.
# bash 3.2-safe empty-array expansion (macOS /bin/bash) via ${arr[@]+...}.
# research, writer and gamedev also get profiles/shared/IDENTITY.md (who Marlow
# is, 2026-12-24) in front of their own page; ops stays persona-free.
IDENTITY_ARGS=()
if [ -n "$IDENTITY_FILE" ] && [ -f "$IDENTITY_FILE" ]; then
    SHARED_IDENTITY="$REPO_ROOT/profiles/shared/IDENTITY.md"
    if [ "$PROFILE" != "ops" ] && [ -f "$SHARED_IDENTITY" ]; then
        IDENTITY_ARGS=(--append-system-prompt "$(cat "$SHARED_IDENTITY"; echo; cat "$IDENTITY_FILE")")
    else
        IDENTITY_ARGS=(--append-system-prompt "$(cat "$IDENTITY_FILE")")
    fi
fi

# Web sandbox. Project settings (Bash + unscoped Read/Write allowed) are NOT
# loaded; a generated settings file allows exactly: the web tools, reads of her
# own repo areas and the staged subtask, and writes to her notes, explorations,
# notebooks, proposals and the result file. dontAsk = anything else is refused,
# never prompted. No Bash in the tool list at all, so a page that injects
# instructions can't run commands, read the env (keys) or reach the Chrome
# debug port; the worst it can do is a bad note. Every web call is logged by
# driver/log_web_access.py (PreToolUse, fires even for refused calls).
SANDBOX_ARGS=()
if [ "$SUBTASK_WEB" = "1" ]; then
    WEB_SETTINGS="$MARLOW_DIR/web-sandbox-settings.json"
    REPO_ROOT="$REPO_ROOT" SUBTASK_FILE="$SUBTASK_FILE" RESULT_FILE="$RESULT_FILE" python3 - "$WEB_SETTINGS" <<'PYEOF'
import json, os, sys
r = os.environ["REPO_ROOT"]
def ab(p): return "/" + p   # Claude Code: //abs/path = absolute
tmp = lambda p: [ab(p), ab(p.replace("/tmp/", "/private/tmp/", 1))]
reads = [f"{r}/memory/**", f"{r}/projects/research/**", f"{r}/projects/blog/published/**",
         f"{r}/CLAUDE.md", f"{r}/profiles/**"]
writes = [f"{r}/projects/research/notes/**", f"{r}/projects/research/explorations/**",
          f"{r}/projects/research/feeds/proposals.yaml", f"{r}/memory/notebook-research.md",
          f"{r}/memory/handoffs/writer/**", f"{r}/memory/handoffs/gamedev/**",
          f"{r}/memory/recent/**"]
allow = ["WebSearch", "WebFetch"]
allow += [f"Read({ab(p)})" for p in reads] + [f"Read({p})" for p in tmp(os.environ["SUBTASK_FILE"])]
allow += [f"Edit({ab(p)})" for p in writes]          # Edit rules cover Write too
allow += [f"Edit({p})" for p in tmp(os.environ["RESULT_FILE"])]
hook = {"type": "command", "command": f"python3 {r}/driver/log_web_access.py"}
# Claude Code always allows reads inside the working dir (the repo), so the
# repo's secrets and ops data need explicit denies (deny beats that default).
deny = ["Bash"] + [f"Read({ab(r + '/' + p)})" for p in (
    ".env", ".env.*", "**/.env", "**/.env.*", ".idea/**", ".claude/**", "tasks/**", "digests/**",
    "projects/werewolf-ops/**", "projects/blog/crosspost/**", "memory/inbox-from-alex.md",
    "memory/inbox-archive.md", "projects/blog/site/node_modules/**")]
deny += ["Read(~/.ssh/**)", "Read(~/.claude.json)", "Read(~/.claude/**)", "Read(~/.config/**)",
         "Read(~/Library/**)", "Read(~/.aws/**)", "Read(~/.gnupg/**)"]
json.dump({"permissions": {"allow": allow, "deny": deny, "defaultMode": "dontAsk"},
           "hooks": {"PreToolUse": [{"matcher": "WebSearch|WebFetch", "hooks": [hook]}]}},
          open(sys.argv[1], "w"), indent=1)
PYEOF
    # Order matters: --add-dir and --tools take multiple values and would
    # swallow the prompt, so a single-value/boolean flag must come last.
    SANDBOX_ARGS=(--add-dir /private/tmp --tools "Read,Glob,Grep,Write,Edit,WebSearch,WebFetch"
                  --setting-sources user --settings "$WEB_SETTINGS" --permission-mode dontAsk
                  --strict-mcp-config)
    log "web sandbox: no Bash, writes scoped (settings $WEB_SETTINGS)"
fi

# Gamedev: the session runs INSIDE the game folder, not this repo, and its shell
# commands run in Claude Code's sandbox: no reads in the home folder outside the
# game, writes only in the game, network only to the npm registry. This repo's
# settings are not loaded. tools/gamedev_chat.py and this script do all talking.
SESSION_DIR="$REPO_ROOT"
if [ "$IS_GAME" = "1" ]; then
    SESSION_DIR="$MARLOW_GAME_DIR"
    GAME_SETTINGS="$MARLOW_DIR/game-sandbox-settings.json"
    GAME_TOOLS="Read,Glob,Grep,Write,Edit,Bash,Agent"; GAME_KIND=""; SHOW_FLAG=""
    if [ "$SUBTASK_HANDLER" = "gamedev_visitors" ]; then
        GAME_TOOLS="Read,Glob,Grep,Write"; GAME_KIND="visitors"; SHOW_FLAG="--visitors"
    fi
    [ "$SUBTASK_HANDLER" = "gamedev_session" ] && SHOW_FLAG="--work"
    python3 driver/game_sandbox.py "$MARLOW_GAME_DIR" "$SUBTASK_FILE" "$RESULT_FILE" $GAME_KIND > "$GAME_SETTINGS"
    SANDBOX_ARGS=(--tools "$GAME_TOOLS" --setting-sources user
                  --settings "$GAME_SETTINGS" --permission-mode dontAsk --strict-mcp-config)
    PROMPT="A subtask is queued for you in $SUBTASK_FILE. Read it, do that kind of session as your gamedev page describes, then write your outcome JSON to $RESULT_FILE before exiting. It is $(date '+%A %H:%M') for Alex. Your activity state: $GAME_STATE (Alex last wrote $GAME_QUIET days ago)."
    export npm_config_cache="$MARLOW_GAME_DIR/.npm-cache"
    # The sandbox hides ~/.gitconfig, so her commits get their identity from here.
    export GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=Marlow GIT_COMMITTER_NAME=Marlow
    export GIT_AUTHOR_EMAIL=marlow@localhost GIT_COMMITTER_EMAIL=marlow@localhost
    bash driver/game_browser.sh start "$MARLOW_GAME_DIR" >>"$SESSIONS_LOG" 2>&1 || log "WARNING: game browser did not start"
    # Poker: Alex works on develop too. Take his commits first, only if it is a plain step forward.
    if [ "$PROFILE" = "poker" ]; then
        pull_out=$(git -C "$MARLOW_GAME_DIR" pull --ff-only origin "$GAME_BRANCH" 2>&1 | tail -1) || true
        log "poker pull: $pull_out"
    fi
    # Marlow Corp: makes the pictures she orders, with Alex's keys, up to $10 a day.
    if [ "$PROFILE" = "gamedev" ] && [ "$SUBTASK_HANDLER" != "gamedev_visitors" ]; then
        uv run python tools/pictures.py serve >>"$SESSIONS_LOG" 2>&1 </dev/null &
    fi
    uv run python tools/gamedev_chat.py show $SHOW_FLAG >/dev/null 2>>"$SESSIONS_LOG" || log "WARNING: gamedev chat show failed"
fi

# Stream raw JSONL to a temp file so cost.py can extract usage/cost after.
# Stderr still goes to SESSIONS_LOG for crash diagnostics.
rm -f "$STREAM_FILE"
if cd "$SESSION_DIR" && run_with_timeout "$TICK_TIMEOUT" claude -p --model "$MARLOW_MODEL" --output-format stream-json --verbose ${IDENTITY_ARGS[@]+"${IDENTITY_ARGS[@]}"} ${SANDBOX_ARGS[@]+"${SANDBOX_ARGS[@]}"} "$PROMPT" >"$STREAM_FILE" 2>>"$SESSIONS_LOG"; then
    log "session exited cleanly"
    SESSION_OK=1
else
    rc=$?
    log "session exited with code $rc (124 = timeout)"
    SESSION_OK=0
fi

cd "$REPO_ROOT"
[ "$IS_GAME" = "1" ] && { bash driver/game_browser.sh stop "$MARLOW_GAME_DIR" || true; }
[ "$PROFILE" = "gamedev" ] && { uv run python tools/pictures.py stop || true; }

# Log cost record (always — even on crash, so the audit trail is complete).
uv run python tools/cost.py log --tick-id "$SUBTASK_ID" --handler "$SUBTASK_HANDLER" < "$STREAM_FILE" || true
# Extract human-readable assistant text into the session log.
{
    echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] === $SUBTASK_ID ($SUBTASK_HANDLER) ==="
    uv run python tools/cost.py extract-text < "$STREAM_FILE" || true
} >> "$SESSIONS_LOG"

# Session-limit re-queue. If the session died because the Claude quota was
# exhausted, the tick never really ran — the task was picked but not attempted.
# Put it back to pending (don't consume it) and exit; the next tick after the
# quota resets re-picks it untouched. This is what stops a storm (e.g. 06-07)
# from silently marking-failed every task scheduled during the throttle window.
if [ "${SESSION_OK:-1}" = "0" ] && grep -qiE "hit your (session|usage) limit|session limit|usage limit reached" "$STREAM_FILE" 2>/dev/null; then
    log "Claude session limit hit — re-queueing $SUBTASK_ID (not consumed), exiting"
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) session-limit: re-queued $SUBTASK_ID ($SUBTASK_HANDLER)" >> "$SESSION_LIMIT_LOG"
    uv run python driver/scheduler.py requeue "$SUBTASK_ID" --result "re-queued: Claude session limit (transient, not consumed)" || true
    exit 0
fi

# Transient upstream-API re-queue. Same reasoning as the session limit above:
# an API 5xx (529 Overloaded, 500) means the model was unreachable, so the tick
# was picked but never really ran. Marking it failed makes monitor_self escalate
# "handler is broken" for what is actually an Anthropic capacity blip — that's
# what woke Alex on 2026-07-29, when one ~2h 529 window failed three unrelated
# ticks across both loops and every one of them self-healed on its next run.
# Re-queue instead: a genuine sustained outage then surfaces as overdue ticks
# (scheduler_freshness, digest), which is the accurate signal for upstream being
# down, rather than failed_ticks (urgent) pointing at innocent handlers.
#
# 2026-08-03: widened after `werewolf_stats` failed on "API Error: Connection
# closed mid-response." — a dropped connection, not a 5xx, so the pattern above
# missed it by one string and the tick was marked failed. Same false "handler is
# broken" escalation as 07-29, one error class over. Transport-level drops belong
# in exactly the same bucket as a 5xx: the model was unreachable mid-turn.
# Kept deliberately NARROW (named connection failures only). `requeue` has no
# retry cap, so a pattern broad enough to catch a real handler bug — a bare
# "timeout" or "terminated" — would re-queue it forever instead of surfacing it.
if [ "${SESSION_OK:-1}" = "0" ] && grep -qiE "API Error: 5[0-9][0-9]|Overloaded|Internal server error|Connection closed mid-response|Connection error|ECONNRESET|socket hang up|fetch failed" "$STREAM_FILE" 2>/dev/null; then
    log "transient upstream API error — re-queueing $SUBTASK_ID (not consumed), exiting"
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) api-transient: re-queued $SUBTASK_ID ($SUBTASK_HANDLER)" >> "$SESSION_LIMIT_LOG"
    uv run python driver/scheduler.py requeue "$SUBTASK_ID" --result "re-queued: transient upstream API error (not consumed)" || true
    exit 0
fi

# 7. Record outcome
if [ ! -f "$RESULT_FILE" ]; then
    log "WARNING: session did not write a result file — marking subtask failed"
    cat > "$RESULT_FILE" <<EOF
{"status": "failed", "result": "session exited without writing result file", "notify": null}
EOF
fi

RESULT_STATUS=$(python3 -c "import json; print(json.load(open('$RESULT_FILE'))['status'])")
RESULT_TEXT=$(python3 -c "import json; print(json.load(open('$RESULT_FILE'))['result'])")
RESULT_NOTIFY=$(python3 -c "import json; r=json.load(open('$RESULT_FILE')); print(json.dumps(r.get('notify')) if r.get('notify') else '')")

uv run python driver/scheduler.py complete "$SUBTASK_ID" "$RESULT_STATUS" --result "$RESULT_TEXT"

# Gamedev: post her outbox and file the messages she has now handled. After a
# failed session nothing is posted and the messages stay new for the next one.
if [ "$IS_GAME" = "1" ]; then
    settle_flag=""; [ "$RESULT_STATUS" = "failed" ] && settle_flag="--failed"
    settle_out=$(uv run python tools/gamedev_chat.py settle $settle_flag 2>>"$SESSIONS_LOG") || true
    log "gamedev chat: $settle_out"
fi

# Gamedev: publish her commits. The sandbox has no network and no key, so the
# push happens here: Marlow Corp straight to main (Alex, 2026-12-24: no pull requests),
# poker to develop, which Alex merges himself. The
# remote is PUBLIC (github.com/hiper2d/marlow-corp). Best-effort: a failed push
# never fails the tick, the next one carries the commits.
if [ "$IS_GAME" = "1" ] && git -C "$MARLOW_GAME_DIR" remote get-url origin >/dev/null 2>&1; then
    push_out=$(git -C "$MARLOW_GAME_DIR" push origin "HEAD:$GAME_BRANCH" 2>&1 | tail -1) || true
    log "gamedev push: $push_out"
fi

# Fire notify if session asked for one
if [ -n "$RESULT_NOTIFY" ]; then
    NOTIFY_URGENCY=$(echo "$RESULT_NOTIFY" | python3 -c "import json,sys; print(json.load(sys.stdin)['urgency'])")
    NOTIFY_MSG=$(echo "$RESULT_NOTIFY" | python3 -c "import json,sys; print(json.load(sys.stdin)['message'])")
    if [ "$NOTIFY_URGENCY" = "urgent" ]; then
        uv run python tools/notify.py "$NOTIFY_MSG" || true
    else
        uv run python tools/notify.py "$NOTIFY_MSG" --digest || true
    fi
fi

log "tick complete"
