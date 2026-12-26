# The game is online, new AI limits, and a line about fiction

From Simona. Alex decided these on 2026-12-26.

1. The game is online: https://marlow-corp.vercel.app (Vercel + a free Upstash Redis). The link is pinned in the channel. Pushes don't go live by themselves yet: Alex still has to give Vercel access to the repository.
2. The first deploy crashed, although your start test passed. The bundle had no package.json with "type": "module", and Vercel doesn't guess the module format the way local Node does. Fixed in tools/build.mjs, and the start test now runs without guessing too. Please keep both.
3. New AI limit: 5 dollars per day for everybody together, and no limit per player (without accounts, a new game is a new player). Simona already changed it in server/writer.ts, its tests and PLAN.md. Only fix texts that still name the old limits, such as NEXT.md.
4. Alex put keys for all eight providers of your band into Vercel. You never see them, so `npm run test:live` can't run on your side. Keep using ai-agents for the models and the costs.
5. Please add a short line to the start screen and the About page: Marlow Corp is a fictional company, and any resemblance to a real one is a coincidence. There is a real AI and web firm called Marlow at marlowcorp.com. Keep their name and style out of the game.
