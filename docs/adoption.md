# Versioned adoption and distribution

Use a reviewed snapshot of selected framework files in one project. The project keeps its own
contracts, implementation, governance and checks. Adoption changes guidance only within the accepted
scope and does not migrate unrelated work.

## Contents

- [Method, agents and tool independence](#method-agents-and-tool-independence)
- [Selected snapshot](#selected-snapshot)
- [Adopt, update and roll back](#adopt-update-and-roll-back)
- [Export and verify](#export-and-verify)
- [Historical baselines](#historical-baselines)

## Method, agents and tool independence

This public repository owns the reusable CodeOOf method and templates. Each project owns its
application of the method, local decisions and agent instructions. Personal preferences remain
separately owned. Applying this framework never requires a maintainer's personal agents or skills.

The [quick start](quick-start.md) works by hand. The checked-in
[`codeoof-project` adapter](../.agents/skills/codeoof-project/SKILL.md) is optional and project-scoped.
It reads the project's adopted snapshot and checks; it is not an installer or a global policy.

SkyView is an independent general-purpose engineering tool for engineers and companies using their
own methods and agents. Neither this framework nor personal guidance is required to build, run, use
or contribute to SkyView. A project may choose and qualify it as a modeling tool. Tool qualification
and optional maintainer-guidance adoption are separate decisions. No running SkyView instance is
required to copy or use framework guidance.

## Selected snapshot

Keep selected framework files under the consumer-owned `.engineering/framework/` directory, retaining
their relative paths. State scope, selected profiles, full source commit, release and local/CI check
entry points in one adoption record. Keep project extensions outside the managed snapshot.

Record a SHA-256 for every managed path and compare the actual inventory to the selection. The lock
may be the checksum file in the quick start or a project-owned structured manifest containing the same
source, selection and hash information. A tag alone is insufficient. Never resolve a floating
`main`, `latest` or version range during CI.

Include the approved baseline's `LICENSE`, `RIGHTS.md` and `THIRD_PARTY_NOTICES.md` with copied
guidance. Original framework content in the selected public tree uses MIT; the license does not
relicense third-party methods, specifications or libraries. Research and operational records are
not adoption guidance.

## Adopt, update and roll back

1. **Authorize one slice.** Choose profiles and inspect the project's accepted baseline, local
   instructions, uncommitted work and protected inputs.
2. **Verify the source.** Select an immutable reviewed release commit and verify its identity against
   the release record. Review compatibility, license/notices and migration notes. Candidate rehearsals
   remain explicitly unreleased.
3. **Preview the exact change.** Select only the required guidance and supporting notices. List every
   managed destination and keep project-authored content outside that selection. For first adoption,
   refuse occupied destinations until their owner resolves them.
4. **Refuse drift before updates.** Compare current files with the old lock and compare inventories.
   Refuse missing, modified, symlinked or unrecognized managed paths. Check parent directories for
   symlinks too. Resolve edits explicitly; do not overwrite drift or recursively clean a project tree.
5. **Apply the reviewed selection manually.** Copy the selected files, preserve notices and record new
   hashes/source/profile scope together. Review the actual diff and confirm protected project inputs
   are unchanged. The supplied exporter does not install or update consumers.
6. **Run the project gate.** Exercise the affected design and implementation checks. If an adapter is
   used, verify that it loads this project's adoption record and snapshot. An agent's summary is not
   test evidence.
7. **Review and integrate.** Record owner acceptance and use the project's normal PR/signing workflow.
   Keep the previous snapshot, lock and accepted record in Git.
8. **Roll back when required.** Revert the adoption change to the prior reviewed snapshot; rerun the
   relevant project gate. Record failures and recovery rather than marking an interrupted update
   complete. Restore any manually changed files from the retained baseline before retrying.

Use the [pilot workflow](pilots.md) to carry one authorized contract change through implementation,
current checks and a compatibility/maintenance assessment in the owning project.

This is a manual procedure. The isolated
[standalone rehearsal](https://github.com/CodeOOf/engineering-framework/tree/main/examples/standalone)
exercises bounded synthetic adoption, drift refusal and rollback; it is not a general installer or
evidence that a particular real project has adopted the framework.

## Export and verify

The bounded [guidance bundle](../distribution/README.md) uses an explicit source
[selection](https://github.com/CodeOOf/engineering-framework/blob/main/distribution/files.json).
From a clean source checkout of the verified release commit, create a new output directory and export:

```sh
mkdir -p artifacts
python3 tools/bundle.py --revision "$(git rev-parse HEAD)" --version "v$(cat VERSION)" --output artifacts/guidance.tar
```

The output must not already exist. Review the archive's paths, bytes and manifest against the selected
source revision. The manifest records supplied provenance and file hashes; it cannot establish Git
cleanliness, signature authenticity or release acceptance. Label working-tree rehearsals `-dev` and
do not represent them as immutable releases.

The source repository and its history, issues and release assets are public surfaces. An export
allowlist only bounds the archive; it does not protect other repository content. Keep confidential
inputs and private evidence outside the public source tree. Public projects do not need a token to
fetch this public framework.

## Historical baselines

The original v0.1.0 release used a reserved-rights private CodeOOf distribution contract. Its signed
source, tag and asset bytes remain historical records. Do not edit them or assume the new release's
grant changes those immutable artifacts. Public MIT distribution began with v0.2.0. Before updating
an existing pin, review the selected release's own scope, source identity and migration notes;
a later prepared version is not a publication receipt. Releasing the framework never updates
consumers automatically.
