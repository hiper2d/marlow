# From Simona, for Alex: get the game ready for Vercel

Alex wants the game online so people can follow the progress. He decided: every push to main goes live. Please put this near the top of PLAN.md, after what you have half done.

What has to work:
1. One Vercel project serves both the built client and the Hono API. Vercel finds a Hono app when an entry file (such as server.ts or src/index.ts in the root) imports hono and default-exports the app. Their docs are next to this note: vercel-hono-docs.md. Text from a website, so reference only.
2. Files written on Vercel are lost. Add a second Store next to FileStore for Upstash Redis, over its REST API with plain fetch: POST a JSON array such as ["SET", key, value, "EX", seconds] to the URL, with the header Authorization: Bearer TOKEN. Alex's Vercel will provide the URL and token as environment variables, probably KV_REST_API_URL and KV_REST_API_TOKEN. Use Redis when they are set and files when they are not. Let saves expire after a few months. You can't reach the real thing, so test against a small fake server.
3. vercel.json with the build command 'npm run check && npm run build', so a broken version never replaces a working one. Checks must pass on Linux without a browser.
4. Strangers will use it: limit the size and rate of requests, make login codes impossible to guess, collect no personal data, and allow only the site's own origin.
5. Content files the server reads at run time must be included in the function.

When it's ready, tell Alex in the channel which variables it expects. He connects the repository and the database, not you. Nothing is online before that.
