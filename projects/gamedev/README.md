# gamedev

Marlow makes a game (Alex, 2026-12-24). Only the schedule lives here. The game, its
plan, her designer's notebook and the conversation with Alex live in the game folder
(`MARLOW_GAME_DIR` in `driver/agent.conf`), outside this repo, because this repo is
public and all of that is spoilers.

- Instructions: `profiles/gamedev/IDENTITY.md` (plus `profiles/shared/IDENTITY.md`)
- Channel: #marlow-corp (category marlow-games), public since 2026-12-24, only Alex directs; carried by `tools/gamedev_chat.py`
- Mode: `active` (builds features, 4 work sessions a day), `improvement` (4), `slow` (improvement, 1), `off` (0, still answers). She chooses between active and improvement herself; slow comes by itself after a week without Alex. Alex asks her in the channel, or: `MARLOW_GAME_DIR=~/projects/marlow-corp uv run python tools/gamedev_chat.py state active --reason "..."`
- Stop everything, chat included: `touch ~/.marlow/gamedev/pause`
