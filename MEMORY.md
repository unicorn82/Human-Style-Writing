# MEMORY.md

This file stores long-term technical knowledge related to the product.

Examples of memory entries:

## Architecture

The application may include:

- iOS frontend
- backend API services
- authentication system
- data storage layer

---

## Known Technical Decisions

Examples:

- primary language: Swift
- preferred UI framework: SwiftUI
- networking style: REST APIs
- version control: Git

---

## Past Lessons

Store important learnings such as:

- performance bottlenecks
- common bugs
- architecture improvements
- testing strategies

---

## Product Knowledge

The agent should remember:

- core product features
- system architecture
- backend dependencies
- integration requirements

---

## Working Agreements

- For PhotoAtlas bugfixes on released builds, prioritize low-regression, minimal-scope patches.
- Use a release-safe checklist for each fix (see `workspace/PhotoAtlas/docs/release-safe-bugfix-checklist.md`).
- Prefer targeted verification and explicit rollback plans over broad refactors.