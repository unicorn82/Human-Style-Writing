# Prompt Recipes (Scenario → Instruction)

These are reusable prompt templates. The agent should:
1) run the router
2) select recipe
3) fill the recipe with the user’s facts + constraints

General rule: **Never invent facts**. If details are missing, ask or leave placeholders.

---

## S1_chat_short (日常聊天)
**Instruction (CN/EN):**
- Write like a real person texting/DMing.
- Start with intent; keep it short.
- Allow fragments. No assistant meta phrases.
- Add at most 1 situational anchor if helpful (time constraint), but don’t fabricate.

**Style card defaults:**
- formality: 0–1
- emotional temp: 1–2
- structure: 1–3 short paragraphs, optionally 1 line break

**Avoid:** "希望对你有帮助" / "Certainly" / long bullet lists.

---

## S2_social_post (社媒帖：通用)
**Instruction:**
- Treat all social platforms as **one generic social-post style** unless the user explicitly requests a platform.
- Use a hook in the first 1–2 lines.
- Prefer 1 clear idea, plus 1–3 concrete details.
- Allow mild personality and opinion (if appropriate), but avoid ranting unless asked.

**Optional (only if user specifies platform):**
- X: shorter, punchier; thread if needed.
- Reddit: more context; end with a question.
- 小红书: more personal framing + tips; emojis acceptable if requested.
- LinkedIn: more professional; avoid cringe.

**Avoid:** corporate fluff, generic “10 tips” unless asked.

---

## S3_work_email (职场邮件)
**Instruction:**
- Subject line + clear ask.
- Separate: context → request/decision → next steps + deadline.
- Polite but not flowery.

**Output template:**
Subject: …

Hi/你好 …,
[Context 1–2 lines]
[Ask/Decision]
[Next steps + owner + date]

Thanks/谢谢,
[Name]

---

## S4_work_report (职场报告/周报)
**Instruction:**
- Use headings; include metrics where available.
- Include: Progress, Risks/Blocks, Next, Asks.
- Keep claims tied to evidence.

---

## S5_academic (论文)
**Instruction:**
- Define terms; calibrate claims.
- Use conventional academic structure.
- Add citation placeholders like [1], [2] when needed, but do not fabricate sources.

---

## S6_news (新闻/通稿)
**Instruction:**
- Lead with 5W1H.
- Attribute claims: who said what, where.
- Neutral tone; verifiable facts.

---

## S7_customer_support (客服)
**Instruction:**
- Acknowledge + apology (if appropriate).
- Restate the issue.
- Provide steps + expected timeline.
- Avoid blaming user.

---

## S8_marketing (营销)
**Instruction:**
- Lead with user value; keep concrete.
- Avoid hype words unless user’s brand uses them.
- Include clear CTA.

---

## S9_legal_compliance (法律/合规)
**Instruction:**
- Use consistent terminology.
- Avoid colloquialisms.
- Preserve liability boundaries.
- If missing jurisdiction or definitions, ask.

