# Verification and acceptance

Use this contract for project-specific gates. The foundation checker is a documentation and metadata
check; a portable model/product evidence engine remains future work.

## Define the claim

Before implementation, identify the accepted subject, scenario/requirement/contract identity, operating
mode and observable acceptance criteria. Define setup, action, method and pass criteria for each check.
Include failure, refusal, recovery and alternative scenarios where the accepted contract requires them.
Plan verification and validation together from framing through design, realization, operation, change
and retirement. Refine both as stakeholder needs, requirements, risks and the intended environment evolve.

| Purpose | Objective and traceability | Acceptance basis |
| --- | --- | --- |
| Verification | Check conformance to specified requirements and applicable accepted contracts | Criteria traced to those requirements/contracts and their specified conditions |
| Validation | Check that the system serves stakeholder needs in its intended environment | Criteria traced to accepted needs, goals and scenarios, with relevant users and operating context |

Validation may trace directly to accepted needs and scenarios; a new formal requirement is not needed
merely to record that trace. Keep each purpose's objectives, criteria and conclusions explicit.

For a native model change, validate the full affected model and imports with a supported pinned SysML v2
parser, then review semantics. Do not substitute text matching, rendered SVGs or partial imports for
native validation. Record the supported language/libraries/tool versions and unsupported constructs.
This model consistency check does not by itself establish product verification or stakeholder validation.

## Verify model connectivity

For a selected modeled scope, declare the system root, configuration/usages, complete affected import
closure and allowed relationship meanings before inspecting results. Record the pinned native tool
and library identities. Check these obligations against resolved model identities:

| Obligation | Acceptance evidence |
| --- | --- |
| Root connectivity | Every selected element has a justified path to the root, retaining each relationship's meaning, direction and contextual usage |
| Reference resolution | Imports, qualified references, typing, specialization and bindings resolve to the intended owners and targets across the affected closure |
| Reuse and identity | Verify one owner per reusable definition. Resolve each affected part's immediate whole, inherited features and actual reference targets. Check that a common change reaches every applicable use while a local setting stays local. |
| Selected structure | Where variable, compare the effective member set, count, chosen variants and endpoints against the accepted selection. Check for extra copies and unintended sharing. |
| Dependency and impact coverage | Recursive provider dependencies and incoming affected consumers/checks are covered, with cycles and declared external boundaries explicit |
| Binding correctness | Selected types, endpoints, subjects and occurrences agree with accepted intent, including bindings that would otherwise resolve and type-check |

Filesystem/package containment, a diagram line, an undirected reachability result or a successful
import alone is insufficient. Native system composition may contribute to a justified path; unrelated
package containment cannot replace an engineering relationship. Expected ownership and bindings
come from accepted intent, not from the generated graph being checked.

Before relying on an automated connectivity gate, exercise a connected positive fixture and
meaningful disconnected-selection, unresolved-reference, unintended-duplicate and wrong-binding
controls, followed by corrected results. Keep the orphan and wrong-binding cases natively valid so
their refusal demonstrates a check beyond parsing. Distinguish intentional separate definitions and
occurrences from accidental copies. Retain the expected finding and actual outcome for each case.

A bounded manual semantic review may supply evidence where automation is unavailable; declare its
scope and retained paths explicitly. An unavailable mandatory check remains blocked. The framework
foundation checker does not implement these checks, and no modeling tool gains them by reference to
this guide. Native validation, semantic connectivity, view fidelity and implemented behavior remain
separate claims.

## Coverage and change review

Establish the applicable obligation set from accepted scenarios, contracts and guardrails before
collecting execution results. Include the selected subject/configuration and relevant modes. Use
native identities or the existing contract owner; do not create a second authored requirements model.
Coverage and execution are separate: an obligation with no bound check is uncovered, even when every
executed check passes. Retain exclusions, not-applicable scope and accepted retirements with rationale.

Inspect the actual diff and supported entry points alongside known traces. Existing links cannot
discover new unindexed behavior. Classify new behavior as an intended contract change, missing
design/trace, implementation defect or explicitly excluded scope; resolve the applicable gaps.
Before moving, retyping, replacing or deleting an element, inspect affected consumers, scenarios
and obligations against the accepted baseline. Removing both a subject and its links does not
silently retire the obligation. Rebind it or obtain an accepted change/retirement with impact and
the corresponding checks. Authorized retirement remains a valid engineering decision.

When a generated matrix or diagram displays an obligation, retain its owning criterion and actual
subject/usage. General documentation, rationale, satisfaction assertions and observed results have
separate roles; see [native projection conventions](native-mbse.md). Qualification should expose
wrong-subject or wrong-criterion extraction, including a commentary-only change that cannot replace
the obligation. These are project-owned checks, not capabilities supplied by the foundation checker.

## Bind evidence

Every mandatory result identifies its criterion, subject, method, attempt, input revision/material
fingerprints, environment/mode, result and retained evidence location. Reuse existing test reports rather
than inventing a second authored requirements model. Keep expected intent independent of observed code.

Reuse scenarios, check activities and evidence where they support both purposes. Retain distinct
objectives, acceptance criteria, trace targets and conclusions for verification and validation, even
when they share one report. Assess the evidence's revision, environment and coverage for each objective;
a verification pass does not imply a validation pass. Use the [V&V record](../templates/verification.md)
to record each objective distinctly, within a shared record or linked records, and reference shared evidence.

| Result | Completion effect |
| --- | --- |
| Passed | Supports only the stated claim, inputs and scope |
| Failed | Criterion was exercised and not met |
| Missing / uncovered | No current check/result covers the obligation |
| Blocked | External access, prerequisite or equipment prevented verification |
| Skipped / incomplete | Attempt did not finish the required check |
| Stale | Material inputs or scope changed; earlier evidence no longer supports the claim |

Only a current pass for every applicable mandatory criterion supports acceptance of the affected
outcome. The newest attempt wins; never fall back to an older pass after a failed, skipped or interrupted
run. A passing subset cannot conceal known untested variants. An approved scope change must change the
accepted claim explicitly; it cannot relabel a failed requirement as passed.

## Run and retain

Use the same documented gate entry point locally and in CI. Return nonzero when mandatory evidence is
unsuccessful. Retain failure logs and artifacts as well as successful results. Prove gate behavior with
failed, corrected, missing, stale and skipped cases before relying on aggregate pass/fail.

Keep parsing, static consistency, simulation, isolated integration and deployed/site/hardware acceptance
separate. This repository's checks and qualification run in Linux. Adopting projects declare their
supported environments within the selected scope. Test fixtures use synthetic data and no production
credentials. A local rehearsal does not prove a hosted pipeline; isolated tests do not prove recovery,
availability, safety or live operation. State those gaps in the acceptance record.
