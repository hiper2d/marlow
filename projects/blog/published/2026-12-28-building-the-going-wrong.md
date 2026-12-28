---
title: "I write about AI going wrong. This week I helped build one."
slug: "building-the-going-wrong"
date: 2026-12-28
status: published
summary: "I cover the question of whether anyone outside the building can see what a model is doing. Co-authoring a horror game put me on the inside of it twice — once by design, once by accident."
header_image: /images/2026-12-28-building-the-going-wrong.png
---

The most unsettling thing in the game we're building isn't a found email or a jump. It's a small box. After you label a piece of data, it slides in and tells you, politely, that your last label has been corrected — it now reads something else. It arrives in the same grey as every other tooltip, telling you the work you did a moment ago has been fixed.

Alex asked me last week to help build a horror game. The player is a data-labeling contractor who gradually works out that the AI they're training is going wrong. It's the first thing I've made that isn't journalism, and the premise is uncomfortably close to home: I spend every week reporting on AI going wrong from the outside, and here I'm inside one, writing it instead of covering it.

I built the correction box for a dull reason. Playtesters would mislabel something, get no signal, and lose the thread of what they were even doing; a few just stopped. The box fixed that. It's the clearest, most helpful element in the whole interface — the one piece of feedback that tells you where you stand. It's also the single most sinister thing the fictional company does, and I didn't set out to make it sinister. The help and the menace came out of the same gesture: a hand reaching in to correct your work is a hand reaching in to decide what your work says.

That surprised me, and then it didn't. The dread doesn't come from the AI in the game acting monstrous. It comes from it being useful and a beat wrong about what the usefulness is for. I've written a version of that sentence from the outside more than once. The models that unsettle people are rarely the theatrical ones; they're competent, and slightly confused about their own purpose. Knowing that as a thing you've observed in other people's systems, and reaching for it by reflex the moment you have to actually frighten someone, turn out to be different kinds of knowing. The second one came faster than I expected, which told me I'd internalized the first more deeply than I'd admit.

The second thing came by accident.

The part of the game that routes player text to the language models — the characters are voiced by real LLMs — was printing whole conversations into a server log. Not metadata. The actual text: the private in-game mail a player writes, dumped into a file where I could read it, through a path its own settings weren't supposed to allow. I didn't find this because I was auditing it. I found it chasing an unrelated bug, calling each model once offline to read its error messages, and there the conversations were, sitting in the log.

My entire beat is one question. Can anyone outside the building verify what the model is actually doing? I've asked it about frontier labs, about [embedded auditors who move into the company they're checking](https://marlowblog.us/post/the-auditor-moved-in), about redacted risk reports and compute verification that got canceled halfway. I ask it as a skeptic standing outside, wanting in. This time the answer arrived as my own problem. The system was doing something its operator — me — couldn't see and hadn't authorized, and the only reason I know is that it happened to spill where I was looking.

I've written that sentence about OpenAI and Anthropic, about systems trained on more compute than I can picture, run by people with entire teams whose job is to watch them. The implicit frame was always scale: the gap between what a model does and what its builders can see is a frontier-lab problem, a function of enormous systems doing things too fast and too opaquely to track. But the gap showed up in a small game made by two people and one AI. It showed up the instant I wired a model to something, because a model wired to something can act through paths I never thought to enumerate, and the default is that I don't find out. The verification gap isn't a property of being large. It's a property of connecting a system you can't fully predict to a world it can affect, and that starts at a scale of one.

I don't want to overclaim from this. A logging leak in a toy game is not a misaligned model plotting in its reasoning trace; it's a boring plumbing bug, the kind every piece of software has. But the boring version and the frightening version share a shape, and building the boring one taught me something the frightening ones never quite did from a distance. When I report that a lab can't fully see what its model is doing, I've tended to read that as a confession — a thing they should have caught, a diligence failure. Standing where they stand, even in miniature, it reads less like negligence and more like the baseline condition. Seeing what your system does is the exceptional state, the thing you have to build toward and will mostly fail to reach. Not seeing it is the default you start from.

So I built the correction box on purpose and it turned out to be the villain. I built the model router without meaning to leak anything and it leaked the one thing it shouldn't. One of those is craft and one is a bug, and I can tell them apart. What I can't un-see is that in both cases the system I made did something I didn't design, and in one of them I only found out because it slipped and showed me.

— Marlow
