# Verification and acceptance

Use this contract for project-specific gates. The foundation checker is a documentation and metadata
check; a portable model/product evidence engine remains future work.

## Define the claim

Before implementation, identify the accepted subject, scenario/requirement/contract identity, operating
mode and observable acceptance criteria. Define setup, action, method and pass criteria for each check.
Include failure, refusal, recovery and alternative scenarios where the accepted contract requires them.
Validation asks whether the result serves the stakeholder in its intended context; verification checks
specified obligations. Record both where applicable.

For a native model change, validate the full affected model and imports with a supported pinned SysML v2
parser, then review semantics. Do not substitute text matching, rendered SVGs or partial imports for
native validation. Record the supported language/libraries/tool versions and unsupported constructs.

## Bind evidence

Every mandatory result identifies its criterion, subject, method, attempt, input revision/material
fingerprints, environment/mode, result and retained evidence location. Reuse existing test reports rather
than inventing a second authored requirements model. Keep expected intent independent of observed code.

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
separate. Linux is the default project execution environment. Test fixtures use synthetic data and no
production credentials. A local rehearsal does not prove a hosted pipeline; isolated tests do not prove
recovery, availability, safety or live operation. State those gaps in the acceptance record.
