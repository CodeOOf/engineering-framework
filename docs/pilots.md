# Prove one adoption in its project

Use a bounded pilot to find out whether the selected framework guidance helps a real engineering
change. The result is a project-owned change and evidence of its accepted outcome, with a short
account of compatibility and maintenance effort. This guide complements [adoption](adoption.md)
and [verification](verification.md); it does not install guidance or authorize a consumer change.

## Contents

- [Select an authorized baseline](#select-an-authorized-baseline)
- [Connect the contract to the check](#connect-the-contract-to-the-check)
- [Exercise the change and recovery](#exercise-the-change-and-recovery)
- [Assess reuse](#assess-reuse)

## Select an authorized baseline

Start in the consuming project's approved checkout. Obtain approval for the exact change, branch,
protected inputs and disclosure boundary before writing. Retain the project's own instructions,
backlog, contract owners, implementation sequence and signing workflow.

An authorized evaluation may use a frozen copy of real project sources before application. Record
its selected source, guidance, tools, check route and protected inputs; label the result as an
isolated evaluation. It does not establish owning-checkout adoption or site operation. Accepting
that narrower outcome for a release requires an explicit scoped owner decision; retain any
deferred application and operational obligations separately.

Read the [adoption record](../templates/adoption.md). Select a released framework commit and only
the profiles needed for the slice. An unreleased candidate trial must be labelled as such; it does
not replace an accepted pin. Use the existing manual [update and rollback procedure](adoption.md#adopt-update-and-roll-back).

In that checkout, capture its current source and work state:

```sh
git rev-parse HEAD
git status --short --branch
```

Keep the full revision, selected framework files and checks in the project-owned adoption record.
Identify uncommitted inputs that the proposal must preserve. If the branch or protected material
changes after review, refresh the proposal against the new baseline before application.

## Connect the contract to the check

Choose one observable change already needed by the project. Read its accepted design or contract
before implementation. Reuse that owner; framework adoption does not require migrating existing
specifications into a new model or generating every template.

| Scope | Follow through the change | Keep as distinct evidence |
| --- | --- | --- |
| Software | Accepted API, behavior or data contract; implementation; caller/configuration; project gate | Contract tests, runtime behavior and deployed operation |
| Infrastructure | Accepted resource or operational contract; IaC/configuration; affected consumers; project gate | Static checks, isolated convergence and applicable site/fault/restore checks |
| Modeled systems | Complete native model/imports; selected populated views; implementation allocation; project gate | Native validity, source/identity preservation, presentation fidelity and implemented verification |

Record setup, action, method and observable pass criteria using the existing
[verification record](../templates/verification.md). Identify the exact local and CI entry point,
required tools and every applicable acceptance variant. State what is outside the authorized slice.

For a contract change, establish the accepted baseline result first. Change the intended contract
independently of the implementation, then show that the old or deliberately incorrect implementation
is rejected. Correct the implementation and affected consumers, and rerun the same gate. Retain each
attempt. A green check that never observes the changed contract cannot demonstrate the change.

## Exercise the change and recovery

Run the project-owned check from the declared environment. Bind results to the tested sources,
inputs and tool versions. Where the accepted contract requires refusal, repeat application,
interruption or recovery, exercise those paths too and verify preserved data and protected inputs.

Keep evidence in the owning project. Distinguish an unavailable environment from a missing
implementation; both leave their required claim incomplete. Report the newest failed, skipped,
missing, stale or blocked result rather than substituting an older pass. Native parsing and a
diagram alone do not prove application behavior or site operation.

Review the actual diff against the authorized proposal. Keep the prior snapshot, lock, accepted
contract and recovery route. Use the project's signed integration workflow; obtain its owner's
acceptance against the newest evidence. A rehearsal in this framework is not that acceptance.

## Assess reuse

After the trial, append a short assessment to the project-owned adoption or verification record:

- Which framework revision, profiles and guidance paths were useful for the accepted slice?
- Which existing practices were retained, and which extensions or conflicts needed resolution?
- Which claims passed, and which limitations or untested obligations remain?
- What extra setup, review, tool/runtime and update effort was actually observed? Record unavailable
  measurements as unknown rather than inventing estimates or targets.
- Can the project repeat its check and recover its previous baseline without personal agent setup?

The framework may publish only an approved public summary of that assessment. Retain private
operational inputs and raw confidential evidence with the project. Review release compatibility
against the selected scope; do not generalize one successful pilot into every domain or tool.
