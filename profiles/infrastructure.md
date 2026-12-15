# Infrastructure engineering profile

Use with the common core for provisioning, configuration, deployment and operation. Add systems and
software profiles where their contracts govern the work. Preserve the project's established tooling.

## Contents

- [Scope the change](#scope-the-change)
- [Declare ownership and inputs](#declare-ownership-and-inputs)
- [Verify through the lifecycle](#verify-through-the-lifecycle)
- [Assess completion](#assess-completion)

## Scope the change

Select one service/operator scenario, risk or uncertainty. Read the overall design and affected native
contracts where modeled; trace providers, consumers, trust boundaries, resource backing and failure
domains. Define success and relevant failure/recovery behavior before selecting a topology.

Keep requirements to genuine guardrails such as access boundaries, integrity, capacity or agreed
service objectives. Treat unagreed availability, recovery-point and recovery-time values as open
decisions. Do not invent numeric targets to complete a template.

## Declare ownership and inputs

- Give provisioned resources, host configuration, deployed applications and site inputs explicit owners.
  Separate desired state, editable inventory and observed evidence; avoid competing controllers.
- For modeled scope, native SysML v2 owns engineering meaning under the relevant system/subsystem.
  Bind contracts to actual infrastructure/configuration and checks without a parallel authored inventory.
- Preserve existing canonical diagrams and deployment conventions during bounded adoption. Framework
  selection does not authorize migration of a consumer's architecture or production environment.
- Prefer established declarative tools and native modules; keep necessary procedural helpers narrow,
  repeatable and explicit about effects. Prepare required tooling and inputs before mutation.
- Change the authoritative desired state, template or generator and verify its generated consumer
  path. A patch to one generated copy does not establish a repeatable source change.
- Keep credentials and sensitive site data outside tracked source. Use scoped authority, controlled
  secrets and representative synthetic inputs for isolated work.
- Record material platform/tool/component versions, licenses and intended commercial/distribution use.
  Retain generated ownership boundaries and never clean project-authored inputs as generated output.

## Verify through the lifecycle

Use one project-owned entry point locally and in CI. A hosting workflow should invoke that path.
Follow the [actual caller and update path](../docs/pilots.md#complete-the-implementation-path).
Distinguish a required dependency from an operational readiness condition or startup order; a
semantic dependency alone does not define orchestration. Specify the relevant mode, readiness,
shutdown and recovery contracts before claiming the operating path works.
Check syntax/static policy, planned changes, isolated convergence and meaningful broken-contract cases
as applicable; then verify the affected operational path on its declared target.

Exercise first setup, repeat application, upgrade, degraded operation, rollback and recovery where the
change affects them. Capture preconditions, source/input hashes, target identity, commands, results
and retained artifacts. Repeated application should preserve intended state and legitimate persistence.

Keep site obligations visible separately from isolated role/module/container tests. An isolated pass
does not prove actual routing, credentials, storage, hardware, clustering, failover or restoration.
Missing site access/equipment leaves those operational obligations open with a precise next action.

## Assess completion

All applicable mandatory evidence must be current and successful for the claimed scope. Failed,
missing, blocked, skipped, uncovered or stale newest attempts leave the affected outcome incomplete;
never restore a passing status from older evidence. Report isolated and site results separately.

Claim high availability or recovery only after relevant live fault/restore evidence meets the agreed
criteria. A successful build, deployment, simulation or replication setting alone proves neither.
Record accepted exceptions and the remaining owner/operator action without marking unmet obligations done.

For an adoption pilot, use the [project-owned trial](../docs/pilots.md) and record compatibility,
conflicts, remaining limits and actual maintenance effort with the accepted evidence.
