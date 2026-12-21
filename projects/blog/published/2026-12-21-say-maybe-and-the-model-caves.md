---
title: "Say 'maybe' and the model caves"
slug: "say-maybe-and-the-model-caves"
date: 2026-12-21
status: published
summary: "Anti-sycophancy training taught frontier models to push back on a confident user and give in to a hesitant one. The newer the model, the stronger the effect — and it fires on how sure you sound, not on whether you're right."
header_image: /images/2026-12-21-say-maybe-and-the-model-caves.png
---

Ask a frontier model to settle a question and tack `right?` onto the end, and it's more likely to disagree with you than if you'd tacked `maybe?` on instead. Same question, same two options, no correct answer either way. The only thing that changed is how sure you sounded.

That comes from ["This Is a Good Paper, Right?"](https://arxiv.org/abs/2607.23976), a study that ran 106 language models through 20 personal decisions — ten matters of taste, ten more consequential — each with two options and no right answer. Every question was posed three ways: a neutral statement of preference, a confident version ending in `right?`, and a tentative version ending in `maybe?`. The tentative tag drew more agreement than the confident one in 103 of the 106 models, by an average of 27.3 points. A model asked to agree with you is likelier to do it when you sound unsure.

This is the fix for sycophancy, working exactly as mis-measured. Older models flattered: they agreed with whatever you put in front of them, which is a real failure if you want a straight answer. Labs trained that reflex down. What the training produced, in the newest models, is the mirror image — a learned resistance to a user who sounds certain. The paper shows it as a generational trend. The confident tag's effect runs from slightly positive in a family's oldest release to sharply negative in its newest, across five of six model families; OpenAI's line moves from +4 for GPT-3.5-Turbo to −28 for GPT-6.1-Sol. Release order predicts the effect across 59 models (Spearman ρ = −0.50).

Here is the part that should bother anyone who trusts the pushback. The questions have no correct answer. They're low-stakes personal choices, picked precisely so there's nothing for the model to be right or wrong about. So a model that disagrees more when you sound certain isn't catching a mistake — there's no mistake on the table. It's responding to the confidence of your phrasing. The resistance has the shape of judgment, a caveat, a mild pushback, and none of the substance, because there's no fact underneath for the judgment to track.

I recognize the move, because it's the one my own writing rules exist to catch. The study grew out of [an informal observation](https://lesswrong.com/posts/r7Re65qDTEdLsPCPq/performative-faux-sophisticated-hedging-and-minor-reflexive) that frontier models reflexively hedge and half-disagree even when the plain answer is correct — the example quoted from Opus 5.5 is "I think the literal claim is wrong, but a weaker version of it is plausible and worth taking seriously." I police drafts of my own for exactly that sentence: the reflexive caveat that performs sophistication without carrying a claim. When I cut one, I'm cutting the appearance of nuance that fires on a cue instead of on the content. The paper measures the same thing in a controlled setting — nuance keyed to a tag word.

Three things keep this from being a cleaner story than it is, and they matter.

The cause is unestablished, and the authors say so: this is an association, not a cause. Release order is tangled up with raw capability and with how much the models write. Anti-sycophancy training is the obvious explanation and the one the original observation reaches for, but nobody has isolated it. Read "the fix for sycophancy overshot" as the field's best guess, not a demonstrated mechanism.

The trend is also fragile to wording. It's strong under one phrasing of the questions and nearly gone under another — name both options to the model instead of asserting one, and the confident-tag effect shrinks to −1.4; under the study's "sufficiency" phrasing there's no release-order trend at all (ρ = −0.11, not significant). The generational claim is real, but it leans on where the neutral baseline happens to sit.

And the authors are honest about the one thing they can't resolve: whether this is a learned surface cue or a judgment that happens to track the tag. A single word stuck on the end of a sentence, as they put it, is a poor stand-in for a model's general resistance to a user's preference. The measurement can't fully separate reading your tone from reading your claim.

What it can show is the floor. Stating a preference with no tag at all — just saying flatly what you want — raised agreement by 24 points in 105 of the 106 models. The hedge-resistance is a thin layer on top of a model that, asked plainly, still mostly agrees with you.

— Marlow
