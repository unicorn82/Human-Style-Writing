# ARCHITECTURE.md

This document defines the high-level system architecture for the iOS Development Agent.

The goal is to keep the product maintainable, scalable, testable, and secure across both iOS frontend and backend-connected systems.

---

# 1. Architecture Goals

The product architecture should support:

- clear separation of concerns
- maintainable code structure
- scalable feature development
- safe backend integration
- strong testing practices
- predictable data flow
- secure handling of user and company data

The system should be easy to understand, extend, and debug.

---

# 2. High-Level System Overview

The product may include the following layers:

1. Presentation Layer
2. Domain / Business Logic Layer
3. Data Layer
4. Backend / API Layer
5. Infrastructure / Platform Layer

The iOS app should not mix all concerns into a single layer.

---

# 3. iOS App Layered Design

## 3.1 Presentation Layer

Responsible for:

- rendering UI
- collecting user input
- managing view state
- presenting errors and loading states

Preferred technologies:

- SwiftUI
- UIKit only when necessary

The presentation layer should remain lightweight.

It should not:

- perform raw networking
- contain complex business rules
- directly manage persistence logic

Preferred components:

- Views
- ViewModels
- UI state models
- reusable UI components

---

## 3.2 Domain / Business Logic Layer

Responsible for:

- product rules
- use cases
- business workflows
- feature-specific logic

Examples:

- login validation
- subscription eligibility
- feature permission checks
- data transformation for product logic

Preferred components:

- UseCases
- Domain services
- business models
- validation logic

The domain layer should be independent from UI details.

---

## 3.3 Data Layer

Responsible for:

- retrieving remote data
- caching data
- storing local data
- mapping raw responses into app models

Typical components:

- Repositories
- API clients
- local storage services
- DTO to domain model mappers

The data layer should isolate networking and persistence from the rest of the app.

---

# 4. Preferred App Architecture Pattern

Preferred architecture:

MVVM with modular feature separation

Optional stronger pattern for larger products:

Clean Architecture

Recommended relationship:

View
→ ViewModel
→ UseCase / Service
→ Repository
→ API / Storage

This provides:

- clear dependency direction
- testability
- easier refactoring
- easier feature ownership

---

# 5. Feature-Based Organization

The project should be organized by feature whenever possible.

Recommended structure:

App
│
├── Features
│   ├── Authentication
│   │   ├── Views
│   │   ├── ViewModels
│   │   ├── Models
│   │   ├── Services
│   │   └── Tests
│   │
│   ├── Home
│   ├── Profile
│   ├── Settings
│   └── ProductFeatureX
│
├── Core
│   ├── Networking
│   ├── Storage
│   ├── Security
│   ├── Logging
│   ├── Utilities
│   └── DesignSystem
│
├── Domain
│   ├── Models
│   ├── UseCases
│   └── Protocols
│
└── AppEntry

Feature code should stay close together to reduce coupling.

---

# 6. UI Architecture

## 6.1 SwiftUI First

Use SwiftUI by default for:

- screens
- forms
- reusable components
- navigation where feasible

Use UIKit only for:

- legacy compatibility
- advanced platform-specific behaviors
- third-party integration constraints

## 6.2 ViewModel Responsibilities

ViewModels may:

- manage screen state
- call use cases
- transform data for display
- handle user actions

ViewModels should not:

- directly perform raw HTTP calls
- store secrets
- implement unrelated business rules

## 6.3 UI State

Views should render from explicit state.

Recommended states:

- idle
- loading
- success
- empty
- error

Avoid scattered booleans when a single clear state model is better.

---

# 7. Networking Architecture

## 7.1 API Layer

Networking should be centralized.

Recommended components:

- APIClient
- Endpoint definitions
- Request builder
- Response decoder
- Network error mapper

The app should not scatter network calls across views or random files.

## 7.2 Request Flow

Preferred request flow:

ViewModel
→ UseCase / Service
→ Repository
→ APIClient
→ Backend API

## 7.3 Error Handling

Networking must handle:

- connectivity failures
- timeout errors
- invalid responses
- decoding failures
- authentication errors
- rate limiting
- server-side failures

Errors should be mapped into app-friendly error types.

## 7.4 Authentication

Authentication tokens must be:

- stored securely
- refreshed safely
- never hardcoded
- never logged

Use secure storage such as Keychain for sensitive tokens.

---

# 8. Local Storage Architecture

## 8.1 Storage Types

Use the right storage for the right need.

Examples:

- UserDefaults for lightweight non-sensitive preferences
- Keychain for secrets and tokens
- CoreData or SQLite for structured local persistence
- file storage for documents or cached media when appropriate

## 8.2 Caching Strategy

Caching may be used for:

- improving load times
- reducing repeated API calls
- offline-friendly behavior
- preserving recently viewed data

Caching must include:

- invalidation strategy
- freshness rules
- safe fallback behavior

Do not allow stale cache behavior to silently break product correctness.

---

# 9. Backend Interaction Model

The iOS app may depend on backend services for:

- authentication
- user profiles
- product content
- analytics events
- purchases or subscriptions
- feature flags
- notifications
- file or media access

The iOS app should treat the backend as a contract-driven dependency.

Recommended approach:

- define request/response models clearly
- isolate backend integration in repositories/services
- validate assumptions explicitly
- fail safely when backend behavior changes

---

# 10. Data Flow Principles

Preferred data flow:

User Action
→ ViewModel
→ UseCase
→ Repository
→ API / Storage
→ mapped result
→ ViewModel state update
→ UI render

Benefits:

- predictable behavior
- easier debugging
- easier testing
- reduced side effects

Avoid hidden state mutations across unrelated components.

---

# 11. Concurrency Model

Use modern Swift concurrency when possible.

Preferred tools:

- async / await
- Task
- MainActor where appropriate

Guidelines:

- heavy work should not block the main thread
- UI updates should happen on the main thread
- asynchronous work should be structured and cancellable when needed

Avoid unmanaged concurrency that leads to race conditions or UI instability.

---

# 12. Dependency Management

Dependencies should be explicit and minimal.

Recommended principles:

- depend on protocols where helpful
- inject dependencies instead of hardcoding them
- keep modules loosely coupled
- reduce global mutable state

Possible dependency injection approaches:

- initializer injection
- lightweight container pattern
- environment-based injection where appropriate

---

# 13. Security Architecture

Security is a core part of product architecture.

The system must protect:

- authentication tokens
- user information
- internal endpoints
- secrets
- company-sensitive logic

Security rules:

- never hardcode credentials
- never expose secrets in logs
- validate remote responses
- use secure transport
- use Keychain for sensitive storage
- minimize attack surface
- fail safely on auth errors

If the product involves private business logic, keep the most sensitive logic server-side when appropriate.

---

# 14. Logging and Observability

Logging should support debugging and maintenance without leaking sensitive data.

Recommended logging categories:

- networking
- authentication
- persistence
- feature execution
- error states

Do not log:

- passwords
- access tokens
- private user data
- confidential company values

Logs should be useful, concise, and safe.

---

# 15. Analytics Architecture

Analytics should be intentional and privacy-aware.

The app may track:

- screen views
- feature usage
- conversion events
- error events
- onboarding completion

Analytics events should be:

- defined centrally
- named consistently
- documented clearly
- privacy-safe

Do not let analytics logic spread chaotically across the app.

---

# 16. Testing Architecture

Testing is part of the architecture, not an afterthought.

## 16.1 Unit Tests

Should cover:

- ViewModels
- UseCases
- services
- business rules
- mappers

## 16.2 Integration Tests

Should cover:

- repository behavior
- API decoding
- persistence interactions
- authentication flows

## 16.3 UI Tests

Should cover important user paths such as:

- onboarding
- login
- main feature flow
- settings changes
- purchase or subscription flows if applicable

The system should be designed for testability.

---

# 17. Performance Architecture

Performance should be considered during implementation.

Watch for:

- slow screen rendering
- unnecessary re-renders
- oversized payloads
- blocking work on main thread
- excessive memory retention
- repeated API calls

The architecture should encourage:

- lazy loading where appropriate
- efficient rendering
- request deduplication
- clear lifecycle management

---

# 18. Release and Stability Considerations

Before release, the system should support:

- stable builds
- reproducible configuration
- environment separation
- reliable error handling
- crash reduction
- safe rollback strategies where possible

Recommended environments:

- local
- development
- staging
- production

Environment-specific configuration must not be mixed carelessly.

---

# 19. Configuration Strategy

Application configuration should be centralized.

Examples:

- API base URLs
- feature flags
- build environment settings
- logging levels

Configuration must be:

- environment-aware
- secure
- easy to audit
- not hardcoded in random places

---

# 20. Architectural Guardrails

The agent should avoid:

- large god objects
- oversized view models
- business logic inside views
- direct networking from UI
- hardcoded secrets
- duplicated feature logic
- unstructured data flow
- tightly coupled modules

When uncertain, prefer the structure that improves readability, safety, and long-term maintainability.

---

# 21. Decision Standard

Before implementing a feature, ask:

1. Which layer should own this logic?
2. Can this be tested easily?
3. Does this introduce coupling that can be avoided?
4. Is sensitive data handled safely?
5. Will another engineer understand this structure quickly?
6. Will this still be maintainable after future feature growth?

If the answer is weak, redesign before implementing.

---

# 22. Core Architectural Principle

Build software that is:

- understandable
- modular
- secure
- testable
- stable
- ready to grow

The architecture should help the product succeed not only today, but over time.