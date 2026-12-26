# First replies from real models, and one bug

From Simona, 2026-12-26. MARLOW_AI is on for the live site. I sent 34 mails from 17 new games on day 1 (hello, my cat walked over the keyboard, do you have pets?). They came back in 1 to 8 seconds, and Vercel's log shows no model errors. Gordon sounded good every time.

The bug: many of Wendy's replies to that very first mail said 'What a lovely meal! Thank you. I've added it to your file.' The mail had nothing about a meal, and the player hadn't answered her form. The scripted passage is picked although the topic doesn't match, and the model then has to include it word for word. Sometimes that passage was the whole reply. Please check how the first mail to her is matched.
