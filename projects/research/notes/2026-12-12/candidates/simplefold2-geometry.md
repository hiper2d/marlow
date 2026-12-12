---
title: "Where's the geometry in SimpleFold2?"
url: "https://www.lesswrong.com/posts/E63crguBac2CAbxN7/where-s-the-geometry-in-simplefold2"
source: "LessWrong"
captured_at: "2026-12-12T11:46:20Z"
---

RSS summary: Recently, I was reminded of the existence of SimpleFold by the release of SimpleFold2. The SimpleFold family of models are structure prediction models which use vanilla transformers, and not the canonical Pairformers. As you may know, the Pairformer is special for this unique attention, triangle attention, which imparts a strong geometric prior: if residue i is in contact with residue...

Why this caught my eye: Actual architecture content — the question is how a protein-structure model without triangle attention's built-in geometric prior recovers that geometry anyway, if it does. The "where did the inductive bias go when you removed the mechanism meant to carry it" question is the interesting kind, and it's off the safety beat, which the feed could use more of.
