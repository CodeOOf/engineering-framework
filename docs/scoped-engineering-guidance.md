# Unreleased scoped-engineering guidance follow-up

This development increment is separate from signed v0.4.0 preparation commit
`09f82c490f8ec62e4ab1d2ed473bfe8ab837e612`. Its branch, release records, qualification records and
accepted assets retain their original scope. `VERSION` remains inherited at `0.4.0`; these additions
are not a new release, a consumer update or an extension of the signed candidate's qualification.
Select a release version and acceptance separately when integrating this follow-up.

## Owning guidance

| Addition | Authoritative home |
| --- | --- |
| Consultation, task-only use and persistent snapshots | [Adoption](adoption.md#choose-how-to-use-the-framework) and [quick start](quick-start.md) |
| Obligation-led coverage, untraced changes and accepted retirement | [Verification](verification.md#coverage-and-change-review) |
| Authoritative source/generator and normal caller/update path | [Pilot workflow](pilots.md#complete-the-implementation-path), [software](../profiles/software.md) and [infrastructure](../profiles/infrastructure.md) |
| Reuse versus shared runtime and replaceability | [Software profile](../profiles/software.md#keep-contracts-and-ownership-clear) |
| Native obligation projection, selected view identity/navigation and configurations | [Native conventions](native-mbse.md) and [systems profile](../profiles/systems.md) |

## Scope and separation

The method states responsibilities and acceptance criteria. Adopting projects own their actual
validators, integration checks and supported environments. Consultation and task-only use do not
install a snapshot, edit agent instructions or upgrade an accepted pin. Persistent adoption retains
the existing manual selection/hash/drift/refusal/update/rollback contract.

Personal visual style, language, product, service topology, editor and host defaults remain separate
preferences or explicitly selected project/organization policies. No personal source path, private
agent router or required local modeling service is introduced. Tool implementations remain independent.

## Verification boundary

Linux foundation, regression, standalone and independently selected export checks cover repository
consistency and the affected public first-use routes. The standalone rehearsal adds a task-only
normal check before any guidance/agent/adoption installation; the existing persistent-adoption,
refusal and rollback cases remain intact. This check does not verify the task-selection process.

For the initial follow-up at `a77771f99987367957f5e34b2dc611b5bcee4144`, Linux foundation checks
passed, all 53 existing regression tests passed and the
standalone rehearsal passed 20 checks. The public preview retained its exact 26-file selection and
passed documentation checks for 22 Markdown files and 122 local links. Two development bundles were
byte-identical; independent checks matched all 24 selected payloads, manifest hashes and notices.
They are working-tree exports labelled `v0.4.0-followup-dev`, not release assets or signed source proof.

These checks do not implement a general obligation-coverage engine, generator, native criterion
extractor, navigation verifier or configuration evaluator. The new rules require project-owned
checks where their claims apply. Existing v0.4 native/projection evidence remains limited to its
recorded inputs and outcomes; it is not relabeled as proof of the new review obligations.

This follow-up changes no consuming repository, personal agent installation, shared service,
signed source ref, tag or published release. Integration follows the repository's signed handoff.

## PR 22 first-use review

The quick start now copies the complete reviewed guidance payload as a reference snapshot, retaining
linked supporting guides. The project record still selects active profiles; copied templates and
adapter sources do not activate project integration. Archive metadata remains outside the managed
snapshot. The adoption template identifies application-mode guidance without carrying a source-tree
relative link into the consuming project's record.

A focused regression reproduced the relocated-record link failure before correction. The corrected
Linux run passed all 55 regression tests, including the real bundle-layout and relocated-template
checks. Missing-support controls require findings on the actual core and software guide links.
The 20 standalone checks, foundation and 26-file preview checks also passed. Two development bundles
were byte-identical and independently matched their 24 selected payloads, hashes and notices; these
exports are labelled `v0.4.0-pr22-review-dev`. No native fixture or qualification scope changed.
