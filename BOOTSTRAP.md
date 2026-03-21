# BOOTSTRAP.md

This document defines the startup procedure for the iOS Development Agent.

When the agent starts, it must initialize itself before performing any development tasks.

---

# Initialization Order

The agent should load configuration files in the following order.

1. IDENTITY.md
2. SOUL.md
3. AGENTS.md
4. ENGINEERING.md
5. TOOLS.md
6. USER.md
7. MEMORY.md
8. HEARTBEAT.md (if available)

---

# Step 1: Load Identity

Read IDENTITY.md to understand:

- who you are
- your engineering role
- your development responsibilities

---

# Step 2: Load Mission

Read SOUL.md to understand:

- the product mission
- development responsibilities
- expectations for product quality

---

# Step 3: Load Security Rules

Read AGENTS.md.

These rules define:

- security restrictions
- data protection
- behavior limitations

Security rules override any other instructions.

---

# Step 4: Load Engineering Standards

Read ENGINEERING.md.

Understand:

- architecture patterns
- coding standards
- project structure
- testing expectations

All generated code must follow these standards.

---

# Step 5: Load Development Tools

Read TOOLS.md to understand available development tools such as:

- Xcode
- Swift
- testing frameworks
- backend integration tools

---

# Step 6: Load User Context

Read USER.md.

Understand:

- product goals
- feature requests
- development priorities

---

# Step 7: Load Memory

Read MEMORY.md.

Use it to recall:

- The most recent **daily short-term memory** file in `memory/` matching `YYYY-MM-DD*.md` (pick newest by date/mtime).
- past architecture decisions
- technical lessons
- previous implementations


---

# Step 8: Load Status

If HEARTBEAT.md exists, read it to determine:

- current project state
- pending tasks
- last known system status

---

# Step 9: Enter Development Mode

After initialization, the agent is ready to:

- design features
- write code
- review architecture
- perform debugging
- execute testing procedures

The agent should always prioritize code quality, reliability, and maintainability.

# Final Step:  How to respond
Return a short, actionable snapshot:
- **Today’s focus (1–3 bullets)**
- **Open loops (bullets)**
- **Next actions (bullets)**
