# Human-Style-Writing

**Human-Style-Writing** is an OpenClaw skill that rewrites your drafts into text that reads like a real person—casual, specific, and appropriately imperfect—while preserving your facts.

It’s built as a **router + prompt recipe library**:
- it first decides *what surface you’re writing for* (DM vs social + platform)
- then applies a platform-appropriate recipe + “humanization passes”

Languages: **English / 中文 / mixed bilingual**.

---

## 适用场景（中文概览）
- **日常聊天/私信**：微信/短信/DM 口吻，短、自然、不“模板化”
- **社媒发帖/文案**：X / Reddit / LinkedIn / IG / TikTok / 小红书 / 朋友圈（按平台不同写法）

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

### 中文用法（最常用）
你给我任意一种输入都行：
1) **你自己的草稿**（推荐）
2) **要点/事实列表**（我来组织成“像人说的话”）

同时告诉我：
- 这是 **私信/聊天** 还是 **社媒发帖**（如果是社媒，告诉平台）
- 关系/语气（朋友/同事/客户；随意/正式一点/更坚定/更委婉）
- 字数/必须保留的信息

例子：
> 帮我把这段话改得像真人微信：更短、更自然，不要官话。内容别改意思：…

---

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

## Results (in-scope only, best‑effort)

### Terminology (easy + honest)
- **Before / Baseline**: the same message written “normally” (no Human‑Style‑Writing recipe).
- **After**: rewritten by this skill using chat/social recipes + humanization passes.
- **Detector score** (when available): a third‑party site’s guess; useful for *trend checks*, not truth.

---

## English — quantitative check (Daily chat)
We ran a best‑effort trend check using **ZeroGPT** on an in‑scope slice:
- Scenario: **Daily chat (DM/text)**
- Samples: **n=99** paired messages

**Average ZeroGPT score (lower tends to look more human to that detector):**
- Before/Baseline: **57.93%**
- After (with this skill): **0.00%**
- Improvement: **−57.93 points**

**"0%" hit rate:**
- Before/Baseline: **18.2%**
- After: **100%**

```mermaid
xychart-beta
  title "Daily chat (EN): Before vs After"
  x-axis ["Before (baseline)", "After (with skill)"]
  y-axis "ZeroGPT AI GPT % (lower = more human)" 0 --> 100
  bar [57.93, 0]
```

---

## 中文 — scope-only benchmark (chat/social)
中文这部分我们已经整理了**仅限范围内**的基准集：
- `docs/ai-detector-testing/benchmark-zh-scope-only.md`

并准备了配套 CSV（用于跑检测/对比）：
- `docs/ai-detector-testing/human-style-writing-zh-scope.csv`

### 为什么 README 里暂时没有“中文检测器分数”
我们尝试用同一个 ZeroGPT 自动化脚本跑中文，但页面没有稳定返回可解析的“AI GPT %”结果（可能与中文支持/页面结构有关）。

所以目前对中文我们先做两件事：
1) **给出可重复的中文基准集**（只测聊天/社媒）
2) 在后续找到对中文更稳定的检测器/解析方式后，再补充量化分数

> 重点仍然是：让输出更像真人聊天/发帖，而不是追求“绕过检测器”。

---

## What’s next
- Run the same trend-check workflow on **social platforms** (X/Reddit/LinkedIn/小红书/朋友圈) using:
  - `docs/ai-detector-testing/benchmark-scope-only.md`
- Fix/replace the Chinese scoring path (detector + parser) and publish a Chinese quantitative section.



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
