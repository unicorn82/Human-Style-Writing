# Human-Style-Writing

**Human-Style-Writing** is an OpenClaw skill that rewrites your drafts into text that reads like a real person—casual, specific, and appropriately imperfect—while preserving your facts.

It’s built as a **router + prompt recipe library**:
- it first decides *what surface you’re writing for* (DM vs social + platform)
- then applies a platform-appropriate recipe + “humanization passes”

Languages: **English / 中文 / mixed bilingual**.

---

## What it’s good at
### Daily chat (DM / text)
- quick messages that don’t sound like a template
- apologies, scheduling, follow-ups, gentle pushes, saying “no” without drama
- 1–3 short variants on request (e.g., *soft / normal / firm*)

### Social posts (platform-specific)
- **X/Twitter**: tight, punchy, conversational; optional short threads
- **Reddit**: grounded, not salesy; posts end with a real question; comments respond directly
- **LinkedIn**: professional-but-human; avoids influencer clichés
- **Instagram/TikTok**: caption-first; short, vivid, not over-explained
- **小红书 / 朋友圈**: 中文优先的真实口吻；不“营销号”

---

## Scope (hard constraint)
This skill is intentionally **chat + social only**.

If you ask for **academic writing, news/press, legal/compliance, marketing copy, customer support macros, or work emails/reports**, the skill should **not** imitate those registers.

Instead it will ask one question and redirect:
> Do you want this rewritten as (A) a DM/text message, or (B) a social post? If social, which platform?

---

## How it works (high level)
1) **Route**: DM vs social (and which platform)
2) **Draft**: use the matching recipe (structure, tone, length)
3) **Humanization passes** (mandatory):
   - add concrete anchors *without inventing facts*
   - vary rhythm (avoid symmetric “AI structure”)
   - remove filler + meta phrases
   - scrub common AI/PR tells
4) **Quality gate**: run a checklist and revise once if needed

---

## Usage (in OpenClaw)
### Option A — Rewrite something you already wrote
Provide:
- your draft
- target surface: **DM** or **platform** (X/Reddit/LinkedIn/IG/TikTok/小红书/朋友圈)
- any constraints (length, tone, relationship)

Example prompt:
> Rewrite this to sound like a real person texting a friend. Keep it under 3 lines. Here’s my draft: …

### Option B — Turn bullet points into a post/message
Provide:
- bullets (facts only)
- target surface
- tone

Example prompt:
> Turn these bullets into a Reddit comment. Helpful, not preachy: …

---

## Measured results (best-effort)
We ran a quantitative check using **ZeroGPT** (“AI GPT %”) on **668 paired samples**:
- file: `docs/ai-detector-testing/scope-only-report.md`
- dataset: `human-style-writing-abtest-700-en-scored.complete668.csv` (from the development workspace)

### Overall (n=668)
- **Baseline mean:** 30.21%
- **After using this skill (mean):** 18.43%
- **Average improvement:** **−11.78 points** (skill − baseline)
- Texts at exactly **0%**:
  - baseline: **58.4%**
  - after skill: **71.6%**

### Biggest win (in-scope)
- **Daily chat** (n=99):
  - baseline mean: 57.93%
  - after skill mean: 0.00%
  - mean delta: **−57.93**

### Why “scope-only” matters
In the same evaluation, some off-scope registers (e.g., academic/news) regressed.
That’s why this repo keeps a hard constraint: **chat + social only**.

---

## Repo layout
- `skill/human-style-writing/` — the skill (`SKILL.md` + references)
- `docs/ai-detector-testing/` — benchmark prompts + writeups
- `scripts/` — best-effort scoring/automation helpers

---

## Notes & caveats
- AI detectors are imperfect; treat scores as **directional** rather than definitive truth.
- The skill’s first priority is: **don’t invent facts** and **match the human context** (relationship + tone + constraints).

---

## Contributing / extending
- Add more examples to `skill/human-style-writing/references/fewshot-pack.md`
- Extend platform recipes in `skill/human-style-writing/references/prompt-recipes.md`
- Keep new work within scope unless you explicitly start a separate project for other registers
