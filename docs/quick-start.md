# Start with one project change

Use the CodeOOf method in a repository you own or maintain. For a first infrastructure slice,
model how an operator restores one test file. The restore passes when the recovered file matches
the original checksum. Keep production credentials and data out of the rehearsal.

To explore the modeling workflow first, open SkyView's [Starter system example][starter] and
duplicate it into an editable project. The [SkyView quick start][skyview] covers setup.
The lock commands below use the standard GNU tools available on Linux.

## Set up the project

1. **Pick the slice and profiles.** Use [systems](../profiles/systems.md) for connected architecture,
   [infrastructure](../profiles/infrastructure.md) for provisioning or operations, and
   [software](../profiles/software.md) for application changes. Start with systems and infrastructure
   for the restore example.
2. **Copy the selected guidance.** Use a reviewed framework release with an approved license.
   In that release checkout, use `git rev-parse HEAD` to confirm the full commit against the release
   record. In your project, create `.engineering/framework/`. Copy
   `docs/core.md`, `docs/standards.md`, `docs/verification.md` and your selected profile files
   under it, keeping their relative paths. Include the release's `LICENSE` and applicable notices.
   For a private bundle, use its approved adoption procedure and manifest.
3. **Record the baseline.** Create `docs/framework-adoption.md` from the
   [adoption template](../templates/adoption.md). Fill in scope, owner, source, tag, full commit,
   selected files, tool pins and the project's local and CI checks. Merge the
   [agent entry point](../templates/AGENTS.md) into your root `AGENTS.md`. Name the adoption
   record, the selected core/profile paths and the command that checks the project.
4. **Add the skill if you use Codex.** Copy the
   [`codeoof-project` folder](../.agents/skills/codeoof-project/SKILL.md) into your project's
   `.agents/skills/` from the same baseline. Keep any existing skill contents for review before
   replacing them.

Create the managed-file lock from the root of your project after reviewing the copies.
Check that the managed files are regular files and that the files and their parent directories
contain no symlinks.

```sh
find .engineering/framework -type f -print0 | sort -z | xargs -0 sha256sum > .engineering/framework.sha256
```

If you copied the skill, add its hash from the same directory.

```sh
sha256sum .agents/skills/codeoof-project/SKILL.md >> .engineering/framework.sha256
```

For review, run `sha256sum --strict -c .engineering/framework.sha256` from the project root.
Compare the paths in the lock to the reviewed selection. Commit the lock with the adoption record.

If you use Codex, open a fresh session at your project root and select `$codeoof-project`.
Check that it can name the adoption record, selected revision and verification command.
The project instructions also work without the skill.

## Model, implement and check

| Project path | What goes there |
| --- | --- |
| `architecture/README.md` | Start at System Overall and link to focused subsystem views. |
| `architecture/models/` | Accepted native SysML v2, organized by system and subsystem ownership. |
| `architecture/generated/` | Derived SVGs and Markdown matrices, with the same ownership structure. |
| Existing code, infrastructure and test paths | Implementation, configuration and project-owned checks. |

1. **Describe the expected behavior.** In SkyView, model the operator, backup and restore path
   and the checksum criterion. Keep the affected native model in Git. Review proposed SkyView
   edits against the accepted baseline before incorporating them.
2. **Check the model.** Pin the SkyView release and native checker in the project. Validate the
   affected model and imports using the [native validation guide][native]. Review whether the
   model expresses the intended behavior, then derive the views you need.
3. **Implement and exercise it.** Make the smallest change that satisfies the accepted scenario.
   Run the same project-owned check locally and in CI. For the example, restore the test file and
   compare its checksum. Record the newest result, revision, inputs and environment. Decide on
   acceptance after reviewing both the design and the evidence.

For a Codex rehearsal, ask it to read the adoption record and model and propose the restore
change with its check before editing. The framework supplies instructions and review criteria.
The native validator and project checks supply evidence.

## Revise the framework baseline

Check the current lock, then compare the old and new selected paths and bytes. Resolve missing
or edited managed files, links and unexpected files before replacement. Keep project-specific
instructions outside the snapshot. Review the new release, update the selected files, lock and
adoption record together, and run the project checks. To roll back, revert that adoption change
in Git and rerun the affected checks.

[starter]: https://github.com/Rexus/SkyView/tree/v0.9.0/examples/starter
[skyview]: https://github.com/Rexus/SkyView/blob/v0.9.0/README.md#quick-start
[native]: https://github.com/Rexus/SkyView/blob/v0.9.0/docs/standards.md#run-locally
