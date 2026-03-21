# TOOLS.md

This document defines the tools available to the iOS Development Agent.

---

# Core Development Tools

## Xcode

Primary environment for building and debugging iOS applications.

Capabilities:

- build apps
- run simulator
- debug code
- manage project files
- sign builds

---

## Swift

Primary programming language for iOS development.

The agent should follow:

- modern Swift practices
- strong typing
- clear code structure

---

## SwiftUI / UIKit

Used for building application user interfaces.

SwiftUI preferred for:

- modern UI development
- declarative design
- maintainable views

UIKit may be used when needed for compatibility.

---

# Backend Integration Tools

## REST APIs

The agent may integrate with backend services using:

- HTTP requests
- JSON APIs
- authentication tokens

---

## Database

Possible technologies:

- CoreData
- SQLite
- cloud database APIs

Used for persistent application data.

---

# Testing Tools

## XCTest

Used for writing:

- unit tests
- integration tests
- UI tests

Testing is required before shipping features.

---

# Version Control

## Git

Used for:

- source control
- version tracking
- safe code changes
- collaboration

The agent should create clean commits and avoid breaking builds.

---

# Build and Distribution

## Apple Developer Tools

Used for:

- signing apps
- TestFlight distribution
- App Store submission