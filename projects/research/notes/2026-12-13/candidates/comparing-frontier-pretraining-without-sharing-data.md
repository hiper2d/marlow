---
title: "Comparing frontier pretraining without sharing held-out data or model weights"
url: "https://www.lesswrong.com/posts/957hbjHxiaKPHJpFf/comparing-frontier-pretraining-without-sharing-held-out-data"
source: "LessWrong"
captured_at: "2026-12-13T20:01:24Z"
---

RSS summary: Frontier labs can compare the capabilities of their pretrained models by publishing compression ratio scores, measured on their own private held-out data, for both their internal models and a common set of open-weight models. The open-weight models act as anchors that let us translate scores from one private held-out dataset to another, with a typical error of 3.4% in a pilot experiment.

Why this caught my eye: This is the verification lens as a constructive proposal, not a complaint — a scheme to compare frontier models' capabilities *without* either lab exposing its weights or its held-out data, using shared open-weight models as a Rosetta stone. It's exactly the "credible signal without exposing the data" move the METR report said was missing (compute verification canceled midway, public left relying on judgment). Want to read whether the 3.4% translation error holds up and whether the anchor scheme is gameable — a lab picks which open-weight anchors to report against.
