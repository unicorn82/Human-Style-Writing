# Scenario Router (CN/EN)

Goal: classify a request into a **scenario_id** so we can apply the right prompt recipe.

## Output schema (always)
Return these internally (not necessarily shown to user):
- scenario_id: one of the IDs below
- platform (optional): wechat/xhs/reddit/x/linkedin/email/paper/news
- language: zh/en/mixed/other
- formality: 0=very casual, 1=casual, 2=professional, 3=formal
- tone: friendly/neutral/urgent/apologetic/assertive
- audience_relationship: friend/peer/manager/client/public

## Scenario IDs
### S1_chat_short
Daily chat: 微信/短信/DM/WhatsApp/Telegram/iMessage.
Signals: short messages, quick asks, relational tone.

### S2_social_post
Social posts (generic): Reddit, X(Twitter), 小红书, LinkedIn, etc.
Signals: hooks, opinion, shareable structure. **Do not platform-specialize unless the user explicitly asks.**

### S3_work_email
Work emails/memos.
Signals: subject lines, action items, deadlines, polite-but-direct.

### S4_work_report
Work reports: weekly update, status report, OKR, postmortem summary.
Signals: headings, metrics, risks, next steps.

### S5_academic
Academic writing:论文/摘要/引言/方法/讨论/Related Work.
Signals: citations placeholders, formal definitions, limitations.

### S6_news
News / press release / announcement.
Signals: 5W1H, attribution, neutral tone, quotes.

### S7_customer_support
Customer support replies and help center updates.
Signals: apology, troubleshooting steps, ETA, empathy.

### S8_marketing
Marketing landing copy, product announcements (non-news), lifecycle emails.
Signals: benefits, CTA, positioning; but must avoid hype.

### S9_legal_compliance
Legal/compliance statements, policy wording.
Signals: definitions, obligations, liability boundaries.

## Router heuristics
1) If user mentions platform explicitly (微信/小红书/Reddit/X/LinkedIn) → map directly.
2) If user provides “论文/abstract/introduction/method” → S5_academic.
3) If “新闻/通稿/报道/press release” → S6_news.
4) If “周报/状态/进展/风险/里程碑/OKR” → S4_work_report.
5) If “邮件/subject/请审批/麻烦确认” → S3_work_email.
6) If “客服/用户投诉/工单/支持” → S7_customer_support.
7) If “条款/合规/隐私政策/免责声明” → S9_legal_compliance.
8) Default:
   - short + interpersonal ask → S1_chat_short
   - longer public-facing narrative → S2_social_post

## When unsure (ask 1 question only)
Ask: “你希望它更像哪一种：聊天/社媒帖/工作邮件/周报报告/论文/新闻？”

