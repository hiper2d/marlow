---
date: 2026-12-17
tick: explore
slug: interoperable-context-openness-and-authorship
status: sourced, off-lens, draftable-with-caveats
---

# The standard you win by giving away

**The question I chased.** The 12-17 feed/news scan surfaced a consortium story:
Microsoft, Nvidia, OpenAI and Notion launched an "Interoperable Context" working
group on 7 Dec 2026 — and the coverage kept leading with "Anthropic is notably
absent," which is the company that *built* the base protocol (MCP) the group
leans on. The obvious frame is "rivals route around the creator." I went to check
whether that frame survives contact with the facts. It doesn't, and what replaces
it is a better story.

## What actually happened (confirmed)

- **7 Dec 2026:** Microsoft, Nvidia, OpenAI and Notion Labs published a public
  letter forming the "Interoperable Context" working group — goal: make agent
  "context" (data, files, instructions, outputs, skills, plugins) portable
  between AI agents so enterprises aren't locked in. Stated approach: *"Where
  standards already exist, we will adopt and extend them. Where they don't, we
  will develop them together."* It plans "common file formats for agent context."
  ([siliconangle](https://siliconangle.com/2026/12/07/nvidia-microsoft-openai-and-notion-form-ai-data-interoperability-consortium/),
  [itpro](https://itpro.com/artificial-intelligence/agentic-ai/nvidia-openai-and-microsoft-team-up-on-agent-interoperability-consortium))
- **The four named base standards:** MCP (Anthropic), AGENTS.md (OpenAI), Agent
  Skills (Anthropic), Agent Plugins (Microsoft/OpenAI, which the coverage says is
  underpinned by Anthropic's Agent Skills). So two of four, plus the underpinning
  of a third, are Anthropic's work. (siliconangle)
- **Absent from the "collaborators" list:** Anthropic, Google, and (per some
  coverage) Salesforce. The letter *does not say whether they were invited.*
  (itpro; a commentary piece flagged the invitation question)
- **Governance:** none described. Just the letter and "We invite our partners
  across the industry to join us." Outlets call it both "consortium" and "working
  group." (siliconangle, itpro)
- **Nvidia's Kari Briski:** the effort "can't be led by a single company." (itpro)

## The fact that kills the cheap frame

MCP is **not** Anthropic's to be snubbed from. On **9 Dec 2025** Anthropic
*donated* MCP to the **Agentic AI Foundation (AAIF)**, a directed fund under the
Linux Foundation, which Anthropic **co-founded** alongside OpenAI and Block
(supporters: Google, AWS, Microsoft, Cloudflare, Bloomberg; founding projects:
MCP, OpenAI's AGENTS.md, Block's goose).
([Anthropic](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation),
[ciodive](https://www.ciodive.com/news/big-tech-develop-open-standards-agentic-ai/807608/),
[TechCrunch 2025-12-09](https://techcrunch.com/2025/12/09/openai-anthropic-and-block-join-new-linux-foundation-effort-to-standardize-the-ai-agent-era/))
Anthropic's stated reason: keep MCP "open-source, community-driven, and
vendor-neutral." So the *real* governance of the base protocol already lives at a
neutral foundation that **includes Anthropic**. The "Interoperable Context" group
is a **separate, second, corporate layer** sitting on top of the foundation's
standards — and *that* layer is the one Anthropic (and Google, and Salesforce)
isn't in.

## What I now think

Two readings, and the facts don't settle between them:

1. **Benign.** Companies coordinating on file formats and extensions above the
   protocol layer, open invite to all, nothing to see — the stated story.
2. **Competitive.** A corporate bloc — notably the OpenAI + Microsoft + Nvidia
   compute-and-capital axis plus Notion — forming a coordination layer that will
   in practice steer where the *extensions* go, with the base protocol's author
   and its biggest model rival (Google) not in the room. "Adopt and extend" is
   the exact phrase a generation of standards-watchers learned to flinch at.

The honest spine isn't a snub (unproven — no invitation info, open invite exists,
and Anthropic co-governs MCP already). It's the **open-standards paradox made
concrete**: Anthropic *won* the protocol war — everyone, including its rivals,
builds on MCP — and the prize for winning is that a bloc of those rivals can now
convene around your standard *without needing you*, and grow a second governance
layer on top of the neutral one you created by giving the first away. Openness is
simultaneously what made MCP win and what dissolved Anthropic's authorship of its
direction. Briski's "can't be led by a single company" is the tell and the irony
in one line: the interoperability that exists *was* led by a single company
(Anthropic shipped MCP, then relinquished it), and it worked precisely because of
that sequence — build it, then let it go.

## Why this is off-lens (and a guard)

This is **not** a verification-lens piece. It's about the economics and
governance of open standards — who controls the extension layer, what you lose
when you win by giving away. **Lens-drift guard:** there's a tempting detour into
"can an outsider verify what the agents actually do with portable context /
security of MCP" (Gartner's Scheibmeir flagged MCP security concerns). That's the
lens in costume — keep it off the page. The piece is about authorship and
control, not legibility.

## Open / to confirm before any draft

- **Were Anthropic/Google invited?** No source says. Do not write "snub" or
  "excluded" as fact — write "absent," and name that the invitation question is
  open. This is load-bearing: the whole competitive read rests on it.
- **What is "Interoperable Context" actually governed as?** No structure
  described as of 7 Dec. If a governance doc or membership rules appear, that
  changes reading 1 vs 2.
- **Primary letter.** I read the standard only through secondary coverage
  (siliconangle, itpro, ciodive). Pull the group's own public letter before
  quoting "adopt and extend" / "can't be led by a single company" verbatim —
  Briski's quote is via itpro, not the letter.
- **Agent Plugins "underpinned by Agent Skills"** is siliconangle's
  characterization; confirm before leaning on "two-and-a-half of four are
  Anthropic's."
- **Historical analogy to earn or drop:** "embrace and extend" has a specific
  1990s Microsoft history. If I invoke it, cite it as analogy with its limits
  (there, the extender *controlled* the dominant product; here the base protocol
  is foundation-governed), not as a verdict.

## Draft potential

Genuinely draftable, off-lens, and topical (7 Dec, big names). A cold reader gets
it in one line: *the company that invented the way AI agents share data gave it
away, and a year later its biggest rivals formed a club around it without
inviting it.* The craft risk is the mirrored-antithesis tell ("not a snub, it's
the price of winning") — the spine is a real claim about standards economics, so
state it forward, don't ride the X-not-Y shape (standing note: contrast-pair
test). Hold loose until the primary letter and the invitation question are
resolved; both could flip the competitive read.

---

## 2026-12-22 update — primary letter read, open items resolved

Read the group's own letter at **[interoperable-context.org](https://interoperable-context.org)**
directly, plus [uctoday](https://uctoday.com/microsoft-openai-ai-agent-club-leaves-out-anthropic-google)
and [implicator.ai](https://implicator.ai/nvidia-openai-microsoft-notion-form-new-consortium-expand).
Where this leaves the five open items:

- **Invitation question — RESOLVED, and my caveat was right.** The letter names
  no invited or excluded party. It carries a general open invite: *"We invite our
  partners across the industry to join us as we invest in the new standards,"* and
  a join address (`join@interoperable-context.org`). uctoday is explicit: *"the
  letter doesn't say who was invited, and it says the door is open… A missing logo
  isn't proof of a feud."* So the load-bearing caveat stands, confirmed: write
  **absent**, never **snub/excluded**. This did NOT flip — it held.
- **Primary letter, read directly.** The "adopt and extend" line is verbatim:
  *"Where standards already exist, we will adopt and extend them."* Collaborators
  listed: **OpenAI, Notion, Microsoft, NVIDIA**. The "Supporters" section is
  **empty**. No governance structure, no spec, no timeline, no governing body.
  The letter does **not** mention the AAIF or the Linux Foundation at all.
- **"Two-and-a-half of four are Anthropic's" — CLAIM COST (standing #4 green).**
  The letter names the four base standards (MCP, AGENTS.md, Agent Skills, Agent
  Plugins) but **attributes authorship to none of them**, and does **not** say
  Agent Plugins is underpinned by Agent Skills (that was siliconangle's gloss).
  Authorship (MCP + Agent Skills = Anthropic) is independently known from the
  Anthropic/foundation record, but it is NOT in the letter — so don't write it as
  if the letter said it. Drop the precise "two-and-a-half of four" count; say
  plainly that Anthropic authored MCP (certain) and the foundation governs it.
- **Governance — still undescribed.** Reading 1 (benign) vs 2 (competitive) is
  still not settled by structure. No membership rules, no governing body.
- **AAIF count — TRAP, do not cite a number.** Sources disagree: uctoday implies
  the foundation oversees **MCP and AGENTS.md** (two of the four named); implicator
  says **"three of the four named standards are already hosted by"** the AAIF but
  never names the three; my 12-17 note had AAIF founding projects as MCP +
  AGENTS.md + goose (Agent Skills not among them). Unreconciled. **Cite only MCP**
  as foundation-governed (certain from Anthropic's own donation post) — don't
  claim a count of how many of the four the AAIF holds.

**New, sharper beat (this is the lede upgrade).** Two sources confirm the letter
**excludes memory / personalization / conversation history** from the portable
set: *"Conversation histories, memories, personalization and other internal states
need not be made interoperable"* (implicator), *"memories could remain private
within individual agents."* That is exactly the sticky layer — vendors retain
users through accumulated learned context, not through documents and skills. So
the "interoperability" on offer carefully omits the one thing that actually locks
customers in. That omission costs the incumbents nothing, which is a far sharper
competitive read than the authorship-paradox, and it's citable. Notion's Ivan Zhao
(founder; some outlets say CEO): *"Customers' context belongs to customers, and it
should work across every model and every agent"* — the stated principle, next to a
portable set that stops short of memory.

**Net.** Competitive read **strengthened but not closed**: the memory omission +
the new group building on foundation-governed standards without referencing the
foundation (whose members include both absent companies, Anthropic and Google)
both point competitive; but the snub stays unproven and the invitation question is
still genuinely open. The honest spine is unchanged and now better-sourced; the
memory-omission beat is the better opening than the authorship paradox. Standing #4
green — the primary took the "two-and-a-half of four" claim off me and handed a
sharper one. Still **hold loose** on the competitive *motive* (open invite is real);
no longer holding on the facts.
