# Human-Style-Writing

An OpenClaw skill for **human-like writing** in:
- **daily chat (DM/text)**
- **social posts/captions** (X, Reddit, LinkedIn, Instagram, TikTok, 小红书, 朋友圈)

Languages: **English / 中文 / mixed**.

## Scope (hard constraint)
This project is intentionally **chat + social only**.

If asked for academic writing, news/press, legal/compliance, marketing copy, customer support macros, or work emails/reports, the skill should **redirect** by asking:
> Do you want this rewritten as (A) a DM/text message, or (B) a social post? If social, which platform?

## Repo layout
- `skill/human-style-writing/` — the skill (`SKILL.md` + references)
- `docs/ai-detector-testing/` — evaluation notes and benchmark prompts
- `scripts/` — best-effort scoring/automation helpers

## Evaluation
See:
- `docs/ai-detector-testing/scope-only-report.md`
- `docs/ai-detector-testing/benchmark-scope-only.md`
