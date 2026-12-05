# Systems engineering profile

Use with the common core when behavior crosses software, hardware, people or operating boundaries,
or when connected architecture is needed to control implementation. Adopt one useful scope first.

## Contents

- [Plan one increment](#plan-one-increment)
- [Own the engineering meaning](#own-the-engineering-meaning)
- [Connect realization and verification](#connect-realization-and-verification)
- [Finish the increment](#finish-the-increment)

## Plan one increment

1. Select an actor goal, scenario, interface or uncertainty and declare the system boundary.
2. Describe the observable outcome, main interaction and important alternatives or recovery behavior.
3. Add requirements for genuine guardrails: safety, security, integrity, compatibility or operating limits.
4. Compare feasible responsibilities and solutions; retain unresolved assumptions explicitly.
5. Define subject, setup, action, method and observable pass criteria before implementation.

Use SYSMOD v5 and Agile MBSE as tailored methods; expand detail when a decision requires it.
Scale reviews and evidence to consequence. No fixed diagram inventory or whole-system design freeze is required.

## Own the engineering meaning

- For an adopted modeled scope, native SysML v2/KerML owns definitions, usages, behavior, obligations,
  interfaces, allocations and verification intent. Stable identities connect these across views.
- Organize `architecture/models/` by system/subsystem ownership, normally 1–5 native `.sysml` files
  per owner. Keep its explanations native. The architecture root provides the reader entry point.
- Generate focused SVG views and Markdown matrices under `architecture/generated/`, mirroring ownership.
  Keep tooling, layout and observed evidence outside the semantic source tree.
- Start navigation with a compact System Overall; link the same elements to their focused concerns.
  Logical design explains responsibilities; solution design records selected realizations.
- Keep one semantic source per fact. Derived views select existing identities and typed relationships.
  A layout file, diagram or trace table must not invent or duplicate the authoritative model.
- Preserve an existing project's accepted diagram/model workflow during bounded adoption. A profile
  selection does not authorize wholesale migration or claim that all legacy scope is modeled.

## Connect realization and verification

Bind affected contracts to owning implementation repositories, revisions, paths and checks. Follow
important scenarios directly when no requirement is needed. A shared-contract change reviews every
known consumer, compatibility boundary and relevant failure/recovery case.

Validate the complete affected native model/imports with the pinned supported native parser and
review semantics. Missing tooling or unsupported constructs leave that check blocked. Source-byte
preservation, semantic validation, view fidelity, simulation and implemented behavior are separate claims.
Graphical edits are proposals reconciled against their source baseline before acceptance into Git.

## Finish the increment

Run the same project-owned verification entry point locally and in CI. Retain material input/tool
revisions, scope, command, actual result and artifacts for the newest attempt. All applicable mandatory
evidence must be current and successful; failed, missing, blocked, skipped, uncovered or stale checks
leave the affected outcome incomplete. Never substitute an older pass or a `satisfy` assertion.

Compare observed implementation with accepted intent independently. Fix disagreement or obtain an
accepted contract change with rationale and impact. Report modeled, rendered, implemented and verified
scope separately. A design-only increment may finish with validated intent and defined future checks.
