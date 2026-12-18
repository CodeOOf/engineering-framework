# Common engineering core

Use this core for the explicitly selected task or adopted project scope. Add profiles where their questions apply.
Scale the work to uncertainty, impact and risk; one engineer can hold several named responsibilities.

## Contents

- [Engineering loop](#engineering-loop)
- [Ownership](#ownership)
- [One system, one connected model](#one-system-one-connected-model)
- [Architecture and transformations](#architecture-and-transformations)
- [Tailoring](#tailoring)

## Engineering loop

| Activity | Why and when | Minimum useful result |
| --- | --- | --- |
| Frame | At intake or when scope changes, understand the problem before choosing a product | Subject, boundary, stakeholders, goal/scenario and observable outcome |
| Explore | Where uncertainty or alternatives matter, test assumptions cheaply | Focused model, analysis or prototype; assumptions and rationale |
| Specify | When an obligation must constrain alternatives | Few clear, testable guardrails; responsible subject and acceptance criterion |
| Design | Before changing a boundary or behavior, establish responsibilities and interactions | Relevant logical/solution contracts and affected consumers |
| Realize | Implement one useful slice against accepted intent | Connected code/IaC/configuration, generated artifacts and operating path |
| Verify and validate | On each change, check contract correctness and usefulness in context | Current evidence against every applicable criterion; explicit gaps |
| Baseline and learn | At integration/release, preserve a reproducible state | Reviewed change, pinned inputs, evidence, decision and next useful increment |

These activities iterate and recurse; they are not sequential approval boards. Work from scenarios
directly when no additional requirement is needed. A requirement exists for an essential obligation,
not to restate every function, ticket, implementation step or chosen product.

Plan verification and validation together throughout the system lifecycle. Verify specified requirements
and validate stakeholder needs in the intended environment. Reuse scenarios and evidence where
appropriate, while maintaining distinct objectives, acceptance criteria, traceability and conclusions.
The [verification and acceptance guide](verification.md) defines how to plan and record both purposes.

SYSMOD v5 supplies the methodological backbone: context and stakeholders; problem, needs and objectives;
specification; functional/logical/product architecture as useful; and verification/validation. CodeOOf
uses short connected increments rather than requiring every artifact before implementation. This is
tailoring, not a claim of SYSMOD library or standards conformance. See [standards](standards.md).

## Ownership

| Information | Authoritative owner |
| --- | --- |
| Shared method, rules and reusable templates | A released framework revision |
| Project scope, variation and exceptions | Accepted task/adoption record and local governance |
| Accepted modeled intent | Native SysML v2 sources for the adopted modeled scope |
| Existing unmodeled contract | Its current owning specification/schema until a reviewed migration |
| Selected implementation and operational inputs | Owning code, IaC and versioned configuration; secrets external |
| Work outcome, acceptance and discussion | GitHub issue; PR links the implementation/evidence |
| Significant choice and rationale | Decision record or native model documentation with status/review trigger |
| Observed result | Evidence bound to tested inputs, scope and attempt |
| Roadmap dependencies and release intent | Versioned roadmap linked to issues and milestones |

Keep README short, detailed guides in `docs/`, and legal/governance files at the root. Give each fact
one home. Do not duplicate model semantics in hand-authored JSON, tables or drawings. Layout, external
bindings and observations have separate supporting roles. Preserve established consumer organization
until a bounded migration is authorized.

## One system, one connected model

For an adopted modeled scope, describe each system of interest through one coherent semantic model,
organized into packages, source files and purpose-specific views. These subdivisions do not create independent copies of
the system. Before introducing an element, discover existing definitions, occurrences, dependencies,
providers and consumers across the affected scope. Define reusable concepts once under their
authoritative owner and reuse them through native relationships.

Connect selected elements to the declared system root through meaningful engineering relationships.
Transitive paths are sufficient; add a direct relationship only when it expresses an independently
justified fact. Preserve relationship meaning, direction and contextual identity. Follow dependencies
through their providers and assess change impact through all affected consumers. The
[systems profile](../profiles/systems.md#trace-connectivity-and-change-impact) defines the scoped review.

This is a framework method rule, not a claim that the modeling language mandates one root. It does
not merge independent systems or require every optional library element to belong to the selected
design. Tool presentation capabilities cannot determine which semantic relationships must exist.

## Architecture and transformations

Start with the overall system and descend by subsystem ownership. Separate logical responsibilities
and interfaces from the selected solution and its deployment/assembly. Use concept-first names and
stable identities; products appear where an actual realization choice matters.

For a new single-system source tree, prefer `architecture/model/`; preserve an established layout
until a migration and its consumers are explicitly reviewed. Keep native `.sysml` sources organized
by ownership and derive portable SVGs and Markdown matrices under `architecture/generated/`.
The [native conventions](native-mbse.md#organize-and-reuse-the-native-model) own layout and reuse
details. The architecture root supplies the entry point; views share resolved model identities.

Before a model-to-code/IaC or graphical-to-Git transformation, declare source and output ownership,
supported constructs, pinned tools, conflict detection and protected project inputs. Reconcile proposals
against their originating baseline. Preview and review changes; reject ambiguous mappings and drift.
Regenerate only owned output paths. Prove a meaningful contract change through consumers and checks.

Modeling tool limitations shall not redefine authoritative system semantics. Preserve the modeled
meaning and record unsupported constructs or notation as tool limitations; do not invent replacement
semantics to obtain a picture. See the [native MBSE conventions](native-mbse.md).

Native parser acceptance, semantic correctness, source preservation, view fidelity, generated-output
reproducibility and implemented behavior are separate claims. SkyView is a reference modeling environment; adopting projects select and qualify their tools.
Git remains the accepted project baseline. A live server, diagram or trace is not proof of synchronization.

## Tailoring

Choose the [application mode](adoption.md#choose-how-to-use-the-framework) explicitly. Record the
selected revision, profiles, scope, owners, checks and exceptions in the existing task record or,
for persistent adoption, the project adoption record. An exception states rationale, affected
obligations, compensating check, owner and review trigger. Keep unadopted scope visible without
demanding a repository-wide migration.

Personal preferences and organization/project defaults may guide a selected realization or style.
Label their scope and exceptions; they do not become universal method requirements or prerequisites
for other users. Project authority and accepted pins retain precedence. Changes in safety, external
obligations, shared contracts or operating context trigger renewed review.
