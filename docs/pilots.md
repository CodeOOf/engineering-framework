# Prove one adoption in its project

Use a bounded pilot to find out whether the selected framework guidance helps a real engineering
change. The result is a project-owned change and evidence of its accepted outcome, with a short
account of compatibility and maintenance effort. This guide complements [adoption](adoption.md)
and [verification](verification.md); it does not install guidance or authorize a consumer change.

## Contents

- [Select an authorized baseline](#select-an-authorized-baseline)
- [Connect the contract to the check](#connect-the-contract-to-the-check)
- [Complete the implementation path](#complete-the-implementation-path)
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

Choose the [application mode](adoption.md#choose-how-to-use-the-framework). For task-only use,
record the pin, scope, profiles and check route in the existing task/decision record. For persistent
adoption, use the [adoption record](../templates/adoption.md) and manual
[update and rollback procedure](adoption.md#adopt-update-and-roll-back). Select a released commit and
only the profiles needed for the slice. An explicitly authorized candidate trial is labelled
unreleased and does not replace an accepted pin.

In that checkout, capture its current source and work state:

```sh
git rev-parse HEAD
git status --short --branch
```

Keep the full revision, selected guidance and checks in the task record or persistent adoption record.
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

## Complete the implementation path

Use the actual project workflow. For example, a generated configuration change follows this path:

1. Identify the accepted criterion and its input owner, then the template/generator, generated
   configuration, normal caller and representative consumer. Keep expected intent independent of output.
2. Change the owning source and regenerate only its declared output. Exercise the normal caller's
   validation and configuration binding; an unused helper or test-only substitute is not integration.
3. Check both first setup and existing-install update when the change affects them, including relevant
   readiness, refusal and recovery. Dependency existence alone does not establish runtime readiness.
4. In isolation, patch only a generated copy and confirm the owning regeneration/check route exposes
   that incomplete source change. Correct the owner and rerun. Hold accepted intent fixed while
   changing an implementation property, even when generated implementation files still agree; the
   gate must reject the defect rather than regenerate matching expectations.
5. Review the final diff for new/untraced implementation and lost obligations. Rebind or explicitly
   retire affected contracts, repair imports/links/generator inputs and remove confirmed obsolete
   owned outputs. Preserve authored inputs, unrelated work, state and retained evidence.

This walkthrough defines a project-owned check route, not a supplied generator or installer. An
explicitly design-only task can finish with its declared design evidence and future checks. Report
an unavailable integration check as a gap rather than claim that this guide executed it.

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

After the trial, append a short assessment to the task, adoption or verification record:

- Which framework revision, profiles and guidance paths were useful for the accepted slice?
- Which existing practices were retained, and which extensions or conflicts needed resolution?
- Which claims passed, and which limitations or untested obligations remain?
- What extra setup, review, tool/runtime and update effort was actually observed? Record unavailable
  measurements as unknown rather than inventing estimates or targets.
- Can the project repeat its check and recover its previous baseline without personal agent setup?

The framework may publish only an approved public summary of that assessment. Retain private
operational inputs and raw confidential evidence with the project. Review release compatibility
against the selected scope; do not generalize one successful pilot into every domain or tool.
