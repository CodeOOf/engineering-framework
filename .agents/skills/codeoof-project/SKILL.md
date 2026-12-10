---
name: codeoof-project
description: Apply or review the CodeOOf Engineering Framework for one engineering change in a project that has adopted it. Use for explicit CodeOOf adoption proposals, modeled changes and reviews of design-to-check coverage.
---

# CodeOOf project workflow

1. Start at the target project's root. Read its `AGENTS.md` and adoption record, usually
   `docs/framework-adoption.md`. Identify the authorized scope, full framework revision, selected
   profiles and project check. Verify the managed files against the declared lock. If the record,
   selected files or hashes are missing or inconsistent, report the gap and stop applying that
   baseline. For a requested first adoption, propose one slice using `docs/quick-start.md` and
   `templates/adoption.md` from the reviewed framework release supplied for the task. Ask for the
   source location if needed. Follow the project's approved adoption procedure when it has one.
2. Read the pinned core, selected profiles and verification guide from the project's snapshot.
   Identify one observable outcome and the owning contract. For modeled scope, inspect the affected
   native SysML files and imports. Trace their obligations through the owning code or infrastructure,
   changed consumers and verification. Ask the owner to resolve material changes to accepted intent.
3. Carry the authorized change through the affected paths. Run the project's declared native
   validation where applicable and the relevant project gate. Report the newest result, scope and
   any failed, missing, skipped, blocked or stale evidence against the accepted outcome.
4. For a review or framework update, compare the selected guidance and check requirements with the
   accepted pin. Preview the managed-file diff and surface drift for resolution before replacement.
   Leave project-authored inputs and acceptance decisions with their owners.

Framework guidance and the skill are versioned with the project. Apply local policy, including
review and release permissions, from the project instructions.
