# Versioned adoption and distribution

## Contents

- [Method, agent guidance and tool independence](#method-agent-guidance-and-tool-independence)
- [Selected approach](#selected-approach)
- [Alternatives](#alternatives)
- [Adopt and update](#adopt-and-update)
- [Public consumers](#public-consumers)

## Method, agent guidance and tool independence

CodeOOf's framework owns the shared company engineering method and reusable templates.
[Rexus/codex-guidance](https://github.com/Rexus/codex-guidance) owns the maintainer's personal Codex
preferences and skills across projects. Each project owns its local engineering decisions and agent
instructions. Personal guidance may reference an accepted framework baseline for relevant authorized
work; it does not install or impose the company method in every repository.

SkyView is an independent general-purpose engineering tool for engineers and companies using their own
methods, governance and agents. Neither this framework nor personal Codex guidance is required to build,
run, use or contribute to SkyView. Its generic modeling, view and validation capabilities may support
CodeOOf's method as one workflow. Company-specific process choices stay in the adopting project.

Qualifying SkyView for CodeOOf's needs is separate from changing SkyView's maintainer instructions.
Any proposed framework adoption in the SkyView repository concerns an optional maintainer workflow,
with its own authorization and rights review. Independently authored SkyView instructions remain a
project-owned choice; they do not require a framework distribution grant. Product independence does
not depend on completing the optional public framework distribution or snapshot-updater work.

## Selected approach

Use a reviewed snapshot of selected files under a consumer-owned `.engineering/framework/` directory.
Keep root `AGENTS.md` short: point to the adopted core/profiles and state project extensions. The project
retains its own requirements, architecture, backlog, evidence and policies. Framework instructions are
guidance under the user's authority, not a way to override the user's instructions.

Each snapshot has a lock with schema, repository, release, full source commit, selected profiles and a
SHA-256 for each managed file. Record distribution rights and the approving owner. A tag alone is
insufficient. Never resolve a floating `main`, `latest` or version range during CI.

[The private bundle entry point](../distribution/README.md) describes the bounded content.
`distribution/files.json` is the explicit private bundle allowlist. `python3 tools/bundle.py` creates
a deterministic candidate archive and manifest from it, requiring a full source commit. It never writes
to a consumer. The supplied tool does not install/update files or prove that a supplied commit is a
released baseline. Build from a clean checkout of the verified release commit; compare the manifest and
source revision during release review. Development rehearsals must be labeled unreleased.

From a clean checkout of the verified source baseline, create a new output directory and export:

```sh
mkdir -p artifacts
python3 tools/bundle.py --revision "$(git rev-parse HEAD)" --version "v$(cat VERSION)" --output artifacts/guidance.tar
```

The output name must not already exist. Review `manifest.json` and archive contents before acceptance.
Run the bundler's acceptance checks with `python3 -B -m unittest discover -s tests -p test_bundle.py`.

## Alternatives

| Mechanism | Assessment |
| --- | --- |
| Reviewed vendored snapshot + lock | Selected: works offline, ordinary diff, bounded ownership, no runtime credentials |
| Git submodule | Precise commit but additional checkout/authentication and pointer handling; defer |
| Git subtree | Self-contained but merge/export history overhead; defer |
| Template repository | Useful for initial setup only; no reliable later update contract |
| Private reusable workflows/actions | Useful later for private consumers with explicit access; public consumers cannot rely on private checkout access |
| Package/registry/automatic updater | Defer until repeated manual updates show a maintenance need |

This extends Homelab's provenance, managed-file and conflict principles without importing its generator.
No updater, hosted reusable workflow or semantic evidence engine is claimed in this foundation.

## Adopt and update

1. Authorize one project slice and choose the applicable profiles. Inspect its accepted baseline first.
2. Select an immutable released framework commit and check distribution rights for the destination.
3. Export only allowlisted files, review archive contents and hashes, then create the project lock and
   local adoption record using [the template](../templates/adoption.md).
4. Preview the exact proposed consumer diff. Keep project extensions outside managed files. For an update,
   compare existing files to the previous lock first. Refuse missing, modified, symlinked or unrecognized
   managed paths; resolve local edits explicitly. Never overwrite drift or recursively clean a project tree.
5. Run the project's relevant local/CI gate and verify the agent entry point loads the selected guidance.
6. Record owner acceptance and integrate through a project PR. Retain the old lock and files in Git so
   rollback is a reviewed revert of the adoption change. Re-run affected checks after rollback.

Until an installer is justified and qualified, steps 3–6 are a manual reviewed procedure. An automated
updater later must prove initial install, repeat no-op, modified-file refusal, deleted-file refusal,
protected-input preservation, interrupted update recovery and rollback on synthetic fixture repositories.

## Public consumers

Keep the authoritative repository private. Public adoption needs an explicitly approved sanitized bundle
with an appropriate scoped license and notices, or independently written project-owned instructions.
The candidate bundle currently carries [reserved rights](../RIGHTS.md); it is not approved for public
redistribution. Research, private issue links, operational inputs and unpublished proprietary examples
must never enter public bundles. Do not add a private token to a public CI workflow to fetch this repo.

No consuming repository is changed by this assignment. Public distribution and actual project adoption
are separate work with explicit acceptance and disclosure review.
