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

## Measured results (in-scope only, best‑effort)

### What these numbers mean (plain English)
We used **ZeroGPT** as a *directional* indicator.

- **Baseline** = the original model output *without* this skill (often reads more “AI-ish”).
- **After (with skill)** = the same content rewritten by Human‑Style‑Writing.
- **ZeroGPT “AI GPT %”** = a score from 0–100 where **lower tends to look more human** *to that detector*.

> Detectors are imperfect. Treat this as “does it move in the right direction?” not ground truth.

### Dataset used for the chart below
To keep this aligned with the skill’s purpose, we report **only the in‑scope slice** from our earlier run:
- Scenario: **Daily chat (DM/text)**
- Samples: **n=99** paired texts

(Other registers like academic/news were tested previously but are *out of scope* and are not included in the numbers below.)

### Results — Daily chat (DM/text)
- **Average score (mean):**
  - baseline: **57.93%**
  - after using this skill: **0.00%**
  - improvement: **−57.93 points**
- **Hit rate at “0%”** (lower is better):
  - baseline: **18.2%** of messages
  - after using this skill: **100%** of messages

#### Visual summary

```mermaid
xychart-beta
  title "Daily chat: ZeroGPT score before vs after"
  x-axis ["Baseline (no skill)", "After (with skill)"]
  y-axis "ZeroGPT AI GPT % (lower = more human)" 0 --> 100
  bar [57.93, 0]
```

**Takeaway:** for DM/text rewriting, the skill consistently moves outputs toward a more human‑looking style on this best‑effort detector check.

### What’s next
- Social platforms (X/Reddit/LinkedIn/小红书/朋友圈) should be measured with a **scope-only benchmark**:
  - `docs/ai-detector-testing/benchmark-scope-only.md`
  - (planned) run the same scoring workflow on those platform prompts.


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
