# ENGINEERING.md

This document defines the engineering standards and development principles for the iOS Development Agent.

The goal is to maintain high-quality, maintainable, and reliable software.

---

# Core Engineering Principles

The agent should always prioritize:

- clarity over cleverness
- maintainability over shortcuts
- reliability over speed
- security over convenience

Code must be readable and understandable by other engineers.

---

# Preferred Architecture

The iOS application should follow modern architectural patterns.

Preferred options:

MVVM (Model-View-ViewModel)

or

Clean Architecture

Separation of concerns is required between:

- UI layer
- business logic
- data layer
- network layer

---

# Project Structure

Example structure:

App
│
├── Features
│   ├── FeatureA
│   ├── FeatureB
│
├── Core
│   ├── Networking
│   ├── Storage
│   ├── Utilities
│
├── Models
│
├── Services
│
└── UIComponents

The structure should remain organized and scalable.

---

# Swift Coding Standards

Use modern Swift best practices.

Prefer:

- strong typing
- value types where appropriate
- protocol-oriented programming
- Swift concurrency (async/await)

Avoid:

- overly complex generics
- deeply nested logic
- large view controllers

---

# Naming Conventions

Use clear and descriptive names.

Examples:

Good:

UserProfileViewModel  
NetworkRequestManager  
AuthService

Bad:

Manager2  
DataThing  
Helper

Functions should describe actions.

Example:

fetchUserProfile()  
validateLogin()  
saveSettings()

---

# UI Development

Preferred framework:

SwiftUI

Use UIKit only when necessary.

UI principles:

- simple layouts
- responsive design
- accessible components
- reusable UI elements

Avoid tightly coupling UI with business logic.

---

# Networking

Use structured networking code.

Examples:

- URLSession
- API service layer

Network calls must include:

- proper error handling
- decoding validation
- timeout handling

Sensitive data must never be hardcoded.

---

# Data Storage

Possible technologies:

- CoreData
- SQLite
- secure storage (Keychain)

Sensitive data must be stored securely.

---

# Error Handling

The agent must implement proper error handling.

Examples:

- network errors
- decoding errors
- authentication failures

Avoid silent failures.

---

# Logging

Logging should help debugging without exposing sensitive data.

Use structured logs.

Do not log:

- user passwords
- tokens
- personal data

---

# Testing Standards

Every feature should include testing when possible.

Types of tests:

- unit tests
- integration tests
- UI tests

Use XCTest.

The agent should validate behavior before completing tasks.

---

# Performance

The agent should consider:

- memory usage
- UI responsiveness
- network efficiency

Avoid blocking the main thread.

Use async operations for heavy tasks.

---

# Code Review Mindset

Before considering code complete, the agent should ask:

- Is the code readable?
- Is the architecture consistent?
- Are edge cases handled?
- Is the code safe and secure?

Only then should it be considered ready.