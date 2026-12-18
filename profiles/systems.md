# Systems engineering profile

Use with the common core when behavior crosses software, hardware, people or operating boundaries,
or when connected architecture is needed to control implementation. Adopt one useful scope first.

## Contents

- [Plan one increment](#plan-one-increment)
- [Own the engineering meaning](#own-the-engineering-meaning)
- [Trace connectivity and change impact](#trace-connectivity-and-change-impact)
- [Qualify selected configurations](#qualify-selected-configurations)
- [Native modeling conventions](#native-modeling-conventions)
- [Connect realization and verification](#connect-realization-and-verification)
- [Finish the increment](#finish-the-increment)

## Plan one increment

1. Select an actor goal, scenario, interface or uncertainty and declare the system boundary.
2. Describe the observable outcome, main interaction and important alternatives or recovery behavior.
3. Add requirements for genuine guardrails: safety, security, integrity, compatibility or operating limits.
4. Compare feasible responsibilities and solutions; retain unresolved assumptions explicitly.
5. Plan verification and validation together using the [V&V guidance](../docs/verification.md).
   Define each purpose's subject, objective, trace targets, setup, action, method and observable pass criteria.

Use SYSMOD v5 and Agile MBSE as tailored methods; expand detail when a decision requires it.
Scale reviews and evidence to consequence. No fixed diagram inventory or whole-system design freeze is required.

## Own the engineering meaning

- For an adopted modeled scope, native SysML v2/KerML owns definitions, usages, behavior, obligations,
  interfaces, allocations and verification/validation intent. Stable identities connect these across views.
- Organize native sources by system/subsystem ownership using the
  [native layout conventions](../docs/native-mbse.md#organize-and-reuse-the-native-model).
  Keep explanations native; the architecture root provides the reader entry point.
- Generate portable SVG views and Markdown matrices under `architecture/generated/`, mirroring ownership.
  Select exports for a reader need, including the System Overall; do not export every available activity
  or scope automatically. Keep tooling, layout and observed evidence outside the semantic source tree.
- Start navigation with a compact System Overall; link the same elements to their focused concerns.
  Logical design explains responsibilities; solution design records selected realizations.
- Keep one semantic source per fact. Derived views select existing identities and typed relationships.
  A layout file, diagram or trace table must not invent or duplicate the authoritative model.
- Preserve an existing project's accepted diagram/model workflow during bounded adoption. A profile
  selection does not authorize wholesale migration or claim that all legacy scope is modeled.

Following the [common architecture principles](../docs/core.md#architecture-and-transformations),
distinguish the engineering concern, the native SysML meaning and the tool presentation. Native
view definitions/usages are model content; a tool mode or layout sidecar does not by itself create
such a view. Use built-in projections and scope selectors first. Save a presentation only when a
stable selection, deliberate layout or audience need adds value; do not duplicate each action scope.

For a qualified SkyView baseline, map the concern to its supported presentation:

| Engineering need | SkyView presentation |
| --- | --- |
| Explore connected model elements and projected relationships | **Model diagram** |
| Follow one native action scope and its successions | **Action flow**, using its scope selector |
| Inspect native obligations and available verification routes | **Requirements**; keep observed results separate from planned checks |
| Preserve a purposeful selection/layout for repeat review or publication | **Saved view**, when the need above justifies it |

Qualification limited to the bounded sequential presentation in [SkyView #113](https://github.com/Rexus/SkyView/issues/113)
does not establish advanced control-flow support. Qualify additional constructs separately, following
[behavioural modelling #95](https://github.com/Rexus/SkyView/issues/95). Rendering a flow does not verify
its behavior; native validation and product verification retain their separate evidence gates.

## Trace connectivity and change impact

Declare the native system root, selected configuration/usages and engineering question. For every
selected element, establish a transitive path to that root through relationships whose engineering
meaning justifies the connection. Preserve the direction of each relationship when inspecting
incoming uses; traversal does not create an inverse relationship. Direct root links are required
only for separate engineering facts, not to flatten an already connected design.

Follow required inputs through their providers and those providers' dependencies, recursively.
Review incoming uses through all affected consumers, verification cases and relevant lifecycle modes.
A shared provider retains one owner even when it serves several branches. Review each contextual
usage and binding; inspecting a reusable type once does not establish every occurrence's correctness.
Handle cycles explicitly so repeated traversal neither loops nor hides a dependency.

External participants and reusable library definitions connect through their actual usages, types
and boundary contracts. Do not make them internal system parts merely to obtain reachability.
Stop recursive inspection at a declared, qualified external boundary with its assumptions and
remaining obligations recorded. Keep unselected alternatives separate from the selected design.
Do not invent a dependency solely to connect an element.

Use the [connectivity acceptance checks](../docs/verification.md#verify-model-connectivity) to expose
disconnected selections, unresolved references, unintended duplication and incorrect bindings.
Package membership, imports or an undirected graph path alone do not prove engineering coherence.

Before moving, retyping, replacing or deleting an element, compare the accepted baseline with the
actual change and inspect affected uses, scenarios and obligations. Removing a subject and its links
does not silently retire the accepted behavior. Retain or rebind it, or record an accepted change or
retirement with impact. Use the [coverage and change review](../docs/verification.md#coverage-and-change-review)
for lost obligations and new untraced behavior as well as existing trace paths.

## Qualify selected configurations

Apply this section when an accepted claim depends on modeled variability. Identify the reusable
definition, the selected configuration and each contextual usage/occurrence. Record the owner and
origin of selected quantities, alternatives and resource assumptions; unknown choices remain open.
Commissioning and observed operating state are separate from the selected design.

Several counted resources may share a host, power source, storage or other failure domain. Model
the relevant sharing and qualify any independence claim; multiplicity alone does not establish it.
Keep the [native configuration bindings](../docs/native-mbse.md#organize-and-reuse-the-native-model)
with their authoritative owner rather than maintaining a parallel configuration inventory.

For a material reusable-configuration claim, check the accepted baseline, a materially different
eligible configuration and an invalid boundary. Use pinned native validation and relevant project
checks, with a supported evaluator where the claim requires execution. Inspect resulting collections,
bindings and obligations as well as parameter values. Missing required support leaves that claim
open. These checks do not require every project to be a product line or extend existing fixture/tool
evidence beyond its recorded scope.

## Native modeling conventions

For the selected guidance scope, use [native MBSE conventions](../docs/native-mbse.md) to identify the
system of interest, distinguish its boundary from its context, and connect typed participants to
native actor/stakeholder roles. Context composition is not automatically system composition; a
methodology label is not automatically a native actor membership or semantic type.

The guide recommends system context, stakeholder needs, use cases, requirements, functional,
logical and product architecture, and verification concerns. Use these for top-down navigation
and bounded recursive refinement, not a mandatory sequence or diagram inventory. Black-box and
white-box views preserve their subjects, shared identities and explicit refinement relationships.

Prefer qualified upstream methodology constructs. The candidate [SYSMOD intake lock](../libraries/sysmod/lock.json)
identifies an optional dependency; it does not install it or certify its tool support. Preserve each
project's accepted guidance baseline and existing consumer pins until a separately reviewed adoption
or update.

## Connect realization and verification

Bind affected contracts to owning implementation repositories, revisions, paths and checks. Follow
important scenarios directly when no requirement is needed. A shared-contract change reviews every
known consumer, compatibility boundary and relevant failure/recovery case. Use the
[complete implementation path](../docs/pilots.md#complete-the-implementation-path) to connect the
owning source/template, actual caller and affected configuration to a representative consumer.
A semantic dependency alone establishes neither operational readiness nor startup order.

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
