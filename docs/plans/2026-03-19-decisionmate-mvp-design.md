# DecisionMate MVP Design
Date: 2026-03-19
Status: Approved

## 1) Product goal (MVP)
Build a single-user, offline iOS app that helps users quickly make decisions and reduce decision friction.

Primary success target:
- Fast decision completion for everyday small choices.

## 2) Agreed constraints
- Platform: iOS
- UI framework: SwiftUI
- Minimum OS: iOS 15+
- Storage: local only (UserDefaults / local file), no backend in MVP
- Localization: i18n framework ready from day one, English-first content

## 3) Scenario map
- 2/3 choices: binary/ternary decisions (food, outfit, go/no-go, content pick)
- 4–10 choices: wheel decision
- numeric range decisions (typical <= 100): number draw / lottery style

## 4) Architecture (Option 1: modular MVP)

```
DecisionMate/
  App/
    DecisionMateApp.swift
    AppRouter.swift
  Core/
    Models/
      DecisionMode.swift
      DecisionSession.swift
      DecisionOption.swift
    Services/
      RandomEngine.swift
      DecisionService.swift
      HistoryStore.swift
      LocalHistoryStore.swift
    Localization/
      L10n.swift
  Features/
    Home/
    DiceDecision/
    WheelDecision/
    NumberDraw/
    History/
    Settings/
  Shared/
    Components/
    Theme/
    Utils/
  Resources/
    en.lproj/Localizable.strings
```

### Data flow
Input -> DecisionService -> RandomEngine -> result -> LocalHistoryStore persist -> Result/History UI

## 5) P0 scope (must-have)
1. Dice decision (2/3 options)
2. Wheel decision (4–10 options)
3. Number draw (default 1–100 + custom min/max)
4. History list (save/list/delete/clear)
5. All strings localized via key-based access (English resource first)

## 6) P1 (deferred)
- Multiplayer decision mode
- Weighted random
- Best-of-3 decision
- Remove-then-random flow
- Shareable result cards
- Decision analytics

## 7) Validation and error handling
- Disable action when input invalid
- Explicit validation errors (empty/duplicate/out-of-range)
- Number draw: reject invalid min/max with clear message (no hidden auto-correction)

## 8) Test plan
- Unit tests:
  - Random bounds validity
  - Input validation
- Service integration test:
  - input -> decision -> history persisted
- Manual smoke:
  - End-to-end flow for all 3 modes
  - history delete / clear
  - no hardcoded user-facing strings

## 9) Risks and mitigations
- Risk: animation complexity delays MVP
  - Mitigation: ship lightweight animation first
- Risk: localization debt from hardcoded strings
  - Mitigation: key-based localization mandatory in all views

## 10) Milestones
- M1: project skeleton + three modes functional + local history
- M2: tests + validation polish + UI stabilization
- M3: smoke verification + README + next-iteration backlog
