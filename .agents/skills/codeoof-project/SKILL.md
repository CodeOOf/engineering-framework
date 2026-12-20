---
name: codeoof-project
description: Apply or review the CodeOOf Engineering Framework for one engineering change in a project that has adopted it. Use for explicit CodeOOf adoption proposals, modeled changes and reviews of design-to-check coverage.
---

# CodeOOf project workflow

This optional adapter uses the project's local adopted framework. It needs no personal guidance
repository, global skill or live modeling service. The same workflow can be performed by hand.

1. Start at the target project's root. Read its `AGENTS.md` and adoption record, usually
   `docs/framework-adoption.md`. Identify authorized scope, full framework revision, selected
   profiles and project check. Verify managed file hashes and the actual path inventory against
   the declared lock. If the record, files or hashes are inconsistent, report the gap and stop
   applying that baseline. For a requested first adoption, propose one slice using
   `docs/quick-start.md` and `templates/adoption.md` from the reviewed public source supplied for
   the task. Follow the project's approved adoption procedure when it has one.
2. Read the pinned core, selected profiles and verification guide from the project's snapshot.
   Identify one observable outcome and the owning contract. For modeled scope, inspect affected
   native SysML files and imports. Use the snapshot's `docs/native-mbse.md` to choose parts, references
   and variants before editing structure. Verify the resolved owners, member counts, selected alternatives
   and reference targets. Trace their obligations through the owning code or infrastructure,
   changed consumers and verification. Ask the owner to resolve material changes to accepted intent.
3. Carry the authorized change through the affected paths. Run the project's declared native
   validation where applicable and relevant project gate. Report the newest result, tested scope
   and any failed, missing, skipped, blocked or stale evidence against the accepted outcome.
4. For a review or framework update, compare selected guidance and check requirements with the
   accepted pin. Preview the managed-file diff and surface modified, missing, extra or symlinked
   paths for resolution before replacement. Leave project-authored inputs and acceptance decisions
   with their owners. Use the reviewed rollback baseline if an update cannot be completed.

Framework guidance and this adapter are versioned with the project. Apply local policy, including
review, signing and release permissions, from the project instructions. Do not install guidance,
change a consumer baseline or publish code merely because this adapter is available.
