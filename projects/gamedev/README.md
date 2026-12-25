# gamedev

Marlow makes a game (Alex, 2026-12-24). Only the schedule lives here. The game, its
plan, her designer's notebook and the conversation with Alex live in the game folder
(`MARLOW_GAME_DIR` in `driver/agent.conf`), outside this repo, because this repo is
public and all of that is spoilers.

- Instructions: `profiles/gamedev/IDENTITY.md` (plus `profiles/shared/IDENTITY.md`)
- Channel: #marlow-corp (category marlow-games), public since 2026-12-24, only Alex directs; carried by `tools/gamedev_chat.py`
- Activity state: `active` (4 work sessions a day), `slow` (1, light), `off` (0, still answers). Alex asks her in the channel, or: `MARLOW_GAME_DIR=~/projects/marlow-corp uv run python tools/gamedev_chat.py state slow --reason "..."`
- Stop everything, chat included: `touch ~/.marlow/gamedev/pause`
