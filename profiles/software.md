# Software engineering profile

Use with the common core for services, applications, libraries and engineering tools. Add the systems
profile when a connected native model governs the selected scope; use infrastructure for deployment work.

## Contents

- [Choose a useful slice](#choose-a-useful-slice)
- [Keep contracts and ownership clear](#keep-contracts-and-ownership-clear)
- [Build reproducibly](#build-reproducibly)
- [Verify and release](#verify-and-release)

## Choose a useful slice

Start with one user scenario, defect, contract or uncertainty. Inspect the repository front door,
accepted architecture and affected consumers. Define observable acceptance, including meaningful
failure/recovery behavior. Requirements protect genuine guardrails; avoid turning every feature step,
technology choice or internal helper into a controlled obligation.

Use existing language, stack and lifecycle conventions. Select new boundaries by cohesive responsibility,
owned data and independent evolution value, accounting for the operating cost of a small team.
Keep small internal modules together when a separate service provides no useful autonomy.

## Keep contracts and ownership clear

- Give each API, event, schema and persisted data contract one owner and a compatibility policy.
  Record producers, consumers, version assumptions, failure handling and material external effects.
- Reusing a definition, package, template or contract does not require one shared runtime instance,
  data owner, deployment or failure domain. Review release coupling, state and operating boundaries
  separately; a shared design can have independent occurrences and lifecycles.
- When replaceability is claimed, verify the affected behavioral, compatibility and trust contracts,
  including relevant delivery, ordering, recovery and migration. A common interface or generic name
  alone does not establish interchangeability.
- For modeled scope, read native SysML intent and bind contract identities to actual code/configuration
  and independent checks. Preserve native semantic ownership and owner-based model organization.
- Keep existing canonical diagrams and schemas until an agreed bounded adoption demonstrates a better
  source. A native-model profile does not itself authorize migrating an established repository.
- Review security at affected trust boundaries: authentication, scoped authorization, input handling,
  secrets, tenant/project isolation and idempotency/reconciliation where effects can repeat.
- Keep operational acceptance distinct from API/schema validity. Valid JSON does not establish access
  control, durable execution, correct recovery or successful delivery.

## Build reproducibly

Pin material tools, dependencies and generated inputs. Use the project's declared supported build/test
path; this framework's own checks run in Linux. Record exact-artifact provenance, applicable
license/commercial terms and bundled obligations before introducing dependencies, copied snippets,
generators or templates.

Separate generated outputs from handwritten code; declare permitted refresh paths and extension points.
Change the owning source, template or generator and regenerate its owned output; a generated-copy
patch alone cannot complete the source change. Verify repeatable output, idempotency, stale-output
detection, source preservation and meaningful broken-contract rejection. A generator's license
alone does not determine output rights.

## Verify and release

Expose one project-owned verification entry point locally and in CI; the hosting workflow is an adapter.
Select checks by accepted behavior and affected risk: unit, contract, integration, migration, security,
performance and end-to-end checks as applicable. Avoid tests that only repeat the implementation.

Record newest actual results against source/configuration/tool revisions and retain failure artifacts.
All applicable mandatory evidence must be current and successful. Failed, missing, blocked, skipped,
uncovered or stale checks leave the affected outcome incomplete; an older pass cannot replace them.
Distinguish isolated tests from deployed operation and expose untested acceptance variants.

Review the actual change and entry points for new untraced behavior using
[coverage and change review](../docs/verification.md#coverage-and-change-review). Complete the affected
path across code, consumers, configuration, migration, documentation and rollback. Exercise the
[normal caller and update path](../docs/pilots.md#complete-the-implementation-path) where affected.
Review release compatibility, dependency inventory and evidence before an immutable baseline is accepted.
AI agents implement authorized work; the human owner accepts substantive unresolved trade-offs and releases.

For an adoption pilot, use the [project-owned trial](../docs/pilots.md) and record compatibility,
conflicts, remaining limits and actual maintenance effort with the accepted evidence.
