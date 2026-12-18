# Start with one project change

Use the CodeOOf method in a repository you own or maintain. Select one observable outcome, preserve
existing practices and record the guidance applied to the selected scope. This path works by hand
without an agent, private repository, credentials or running modeling service.

For an isolated rehearsal, use the public source checkout's
[standalone example](https://github.com/CodeOOf/engineering-framework/tree/main/examples/standalone).
It uses synthetic file recovery and checks the recovered bytes against the original checksum. Run
its documented command before adapting that example to a real project.

## Choose the application mode

Use the [application-mode selection](adoption.md#choose-how-to-use-the-framework) to distinguish
consultation from applying the method to an authorized task. Consultation supports reading/review
without declaring project adoption. For task-only application, record the exact revision and scope,
then continue at [design, implement and check](#design-implement-and-check).
No managed snapshot or personal agent installation is required for those modes.

The setup below is the persistent-adoption path. Choose it when the project authorizes a durable
snapshot, hash lock and update/rollback record. An existing accepted project pin retains precedence;
a new task does not upgrade it automatically.

## Set up the project

Use Linux with Git and GNU checksum tools for the commands below. A source checkout's foundation
checks require Python 3.11 or later. A consuming project uses its own implementation tools and checks.

1. **Pick the slice and profiles.** State the outcome, boundaries and owner. Use
   [systems](../profiles/systems.md) for connected architecture,
   [infrastructure](../profiles/infrastructure.md) for provisioning or operations, and
   [software](../profiles/software.md) for application changes. Select only applicable profiles.
2. **Select the baseline.** Choose a reviewed, published framework release and verify its full source
   commit against that release's record and signed tag. Select it explicitly; do not adopt floating
   `main` or `latest`. The published
   [v0.2.0 release](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.2.0) is one
   historical baseline, at `c0bf20167ed53a7404ebe766f9b7385291d583e9`. The published
   [v0.3.0 release](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.3.0) is at
   `00e8e87bdd2d265d9790e28f9b98ab7fd9d8bdfb`. Proposed guidance on a development branch is not
   part of either immutable release. Bind candidate rehearsals to their actual reviewed source and
   file hashes and label exports `-dev`. Review [rights](../RIGHTS.md) for historical terms.
3. **Copy a browsable reference snapshot.** From the reviewed baseline, copy the complete
   [guidance bundle selection](../distribution/README.md) under `.engineering/framework/`,
   preserving relative paths and all license/notices files. If using an archive, copy its selected
   payload files; keep the archive and `manifest.json` outside the managed snapshot as provenance.
   Retain linked supporting guides so core, profile and adoption navigation works after copying.
   Copied profiles, templates and adapter sources are references: the record selects the active
   profiles, and step 5 handles optional project integration. The library lock is intake
   information, not an installed dependency.
4. **Record the scope.** Create `docs/framework-adoption.md` from the
   [adoption template](../templates/adoption.md). Fill in owner, scope, source tag/full commit,
   selected paths, license/notices and the project's local and CI checks. Keep project extensions
   outside the copied guidance. Follow the [adoption procedure](adoption.md) for the full selection,
   review and update contract.
5. **Choose agent integration if needed.** The method works without `AGENTS.md` or a skill.
   For an agent-enabled project, merge the [entry-point template](../templates/AGENTS.md) into the
   project's own instructions. Codex users may also copy the
   [`codeoof-project` folder](../.agents/skills/codeoof-project/SKILL.md) into
   `.agents/skills/` from the same baseline. Review existing contents before adding or replacing it.

From the project root, check that the managed files are regular files and that neither the files nor
their parent directories are symlinks. Review the selected paths, then create the checksum lock:

```sh
find .engineering/framework -type f -print0 | sort -z | xargs -0 sha256sum > .engineering/framework.sha256
```

If you copied the optional skill, add its hash from the same directory:

```sh
sha256sum .agents/skills/codeoof-project/SKILL.md >> .engineering/framework.sha256
```

Run `sha256sum --strict -c .engineering/framework.sha256` from the project root. Compare the lock's
paths to the reviewed selection as well as checking their hashes; a checksum command alone does not
detect unlisted extra files. Review and commit the adoption record, selected files and lock together.

If you use Codex, open a fresh session at the project root and select `$codeoof-project`. Check that it
can identify the local adoption record, selected revision and verification command. No personal skill
installation is required.

## Design, implement and check

1. **Describe the expected behavior.** Start from the project's accepted contract. For the recovery
   example, state which test file is restored and require a matching checksum. Model the affected scope
   when a native model is its accepted owner; a profile selection does not authorize an unrelated
   architecture migration.
2. **Validate the accepted design.** For native SysML v2, pin a supported native parser and its libraries,
   validate the complete affected sources/imports and review meaning. Choose a suitable tool, such as
   [SkyView](https://github.com/Rexus/SkyView), for the project's actual constructs. Parser acceptance,
   view fidelity and executed behavior are separate checks. No optional methodology library becomes
   qualified merely because this guidance references it.
3. **Implement and exercise it.** Make the smallest change that satisfies the accepted scenario. Run
   the same project-owned gate locally and in CI. Record the newest result, source/input/tool pins,
   scope and remaining gaps. Obtain acceptance against the design and evidence.

For a real adoption pilot, follow [the project-owned trial](pilots.md) and record compatibility,
remaining limits and actual maintenance effort with its accepted evidence.

For a new single-system model, prefer native sources under `architecture/model/` and derived views
under `architecture/generated/`, organized by owning system/subsystem. Follow the
[native reuse conventions](native-mbse.md#organize-and-reuse-the-native-model) and
[connectivity checks](verification.md#verify-model-connectivity). Preserve existing source organization
until a bounded migration is authorized. The framework supplies method and review criteria;
the project's validators and checks supply evidence.

## Update or roll back

Check the existing lock and actual managed path inventory before replacing anything. Resolve modified,
missing, extra or symlinked paths explicitly. Review the selected new baseline and exact diff; update
files, notices, lock and adoption record together. Keep the old reviewed snapshot in Git. To roll back,
revert the adoption change and rerun the affected project checks. The
[update procedure](adoption.md#adopt-update-and-roll-back) is manual; no installer is implied.
