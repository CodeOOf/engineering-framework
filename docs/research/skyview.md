# SkyView practice review

Read-only review on 2026-12-05 through the GitHub connector. This record summarizes reusable
engineering practices; it does not redistribute product source or claim independent test execution.

## Contents

- [Inspected baseline](#inspected-baseline)
- [Practices to consolidate](#practices-to-consolidate)
- [Decisions and conflicts](#decisions-and-conflicts)
- [Roadmap evidence and gaps](#roadmap-evidence-and-gaps)
- [Inspection limits](#inspection-limits)

## Inspected baseline

| Ref | Verified identity and state |
| --- | --- |
| Default `main` | `4e362c6193861f718708cecd30b8d4bfd583b672`, protected |
| Active `feat/v0.10-workbench` | `eb0faf363d7004c244b911e4da52b3876f1a1c67`, three commits ahead, none behind `main` |
| Generated `screenshots` | `72bccc9ac9213071445c7c0fc872fc2be1d4cf96` |
| Visibility | Public, MIT; preserve notices and contributor rights |
| Published release | [v0.9.0](https://github.com/Rexus/SkyView/releases/tag/v0.9.0), published 2026-12-04 |
| Backlog snapshot | 95 issues: 79 open and 16 closed; all issue pages read, excluding PRs |
| Open PRs | None returned at inspection |

Sources: [branch collection](https://api.github.com/repos/Rexus/SkyView/branches?per_page=100),
[branch comparison](https://github.com/Rexus/SkyView/compare/4e362c6193861f718708cecd30b8d4bfd583b672...eb0faf363d7004c244b911e4da52b3876f1a1c67),
[issues](https://github.com/Rexus/SkyView/issues).

## Practices to consolidate

| Practice | Evidence and reusable implication |
| --- | --- |
| Concise front door and owned guidance | [Repository map](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/docs/repository-layout.md): README routes readers to architecture, development, operations and contributor guidance. Public AGENTS owns shared project rules; private notes stay ignored. |
| Incremental architecture contracts | [Architecture guide](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/architecture/README.md): native model responsibilities map to implementation, consumers and verification. Coverage is explicitly incremental. |
| Semantic and presentation ownership | [Main AGENTS](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/AGENTS.md): native SysML/KerML owns meaning; saved views own selection/layout. Rendering gaps must preserve valid source. |
| Reproducible validation | [Standards policy](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/docs/standards.md): exact tool/library locks, published default, explicit preview, offline locked replay and meaningful invalid controls. App, model and checker identities remain separate. |
| Honest evidence | Passing native validation, source preservation, projection support, behavioral verification and formal conformance are different claims. Missing tools, stale results and unsupported coverage remain visible. |
| One verification entry point | The native repository gate is shared locally and in CI. Failed artifacts are retained; checked scope is explicit. |
| Backlog authority | Issues, native Status, capability labels and milestones own planning. Repository roadmaps are projections, not a second authored backlog. |
| Small complete changes | Confirm acceptance/dependencies before implementation; split oversized work into independently verifiable issues; link completed scope with `Fixes`, related scope with `Refs`. |
| Supply-chain evidence | Active-branch CI uses immutable action pins, dependency/license review, vulnerability and secret checks, release-bound reports, checksums and attestations. These additions are still unmerged. |

## Decisions and conflicts

1. **Issue lifecycle differs between accepted and proposed guidance.** Main sets In progress when
   implementation starts and In review when committed/ready; a draft PR remains In progress.
   [Active-branch AGENTS](https://github.com/Rexus/SkyView/blob/eb0faf363d7004c244b911e4da52b3876f1a1c67/AGENTS.md)
   tightens this to In progress before the first change, In review after pushing the completed fix,
   status read-back, and all in-scope criteria satisfied before merge. Consolidate the explicit
   lifecycle while recording that the tighter SkyView text is proposed, not merged.
2. **File layout is a tailoring point.** Existing accepted contracts live in `architecture/models/`.
   [#39](https://github.com/Rexus/SkyView/issues/39) and
   [#49](https://github.com/Rexus/SkyView/issues/49) propose `models/` and `src/` peers for generated
   project templates. Preserve existing project ownership; do not make a framework upgrade a rename.
3. **Methodology is policy, assistance is preference.** #49 recommends SYSMOD v5 and Agile MBSE,
   with unrestricted SysML and extensible profiles. [#50](https://github.com/Rexus/SkyView/issues/50)
   keeps personal assistance outside shared project semantics and mandatory validation.
4. **License qualification precedes redistribution.** #49 identifies SYSMOD v5.1.6 as a candidate,
   requiring immutable revision, file-level notices, transitive review and native compatibility.
   The issue is an intention, not evidence that the library has been qualified or shipped.
5. **Protect history without inventing policy.** Live rulesets prohibit main force pushes/deletion,
   require squash PRs, strict `check`/`pendulum`/`sysml` checks and resolved conversations, with zero
   required approvals. Release-tag creation is restricted and updates/deletion prohibited.
   No required-signature rule appeared in the four inspected live rulesets; documentation does
   describe signed release tags. Do not equate documented signing with verified enforcement.

## Roadmap evidence and gaps

[#102](https://github.com/Rexus/SkyView/issues/102) specifies Roadmap as Code, currently Backlog,
target v1.1.0: capability swimlanes, accessible issue tables, milestone triangles, verified
completion distinctions, paginated sanitized snapshots, deterministic offline regeneration,
atomic writes and no empty overwrite on API failure. Dates come from milestones/releases;
inferred spans and provisional plans must be labeled. Native Status is read back, never replaced
with status labels. Generator implementation is not present in the inspected tree.

Milestones recovered from issue metadata: v1.0.0 (2026-12-15) is a committed stable standalone
target; v1.1.0 through v1.5.0 (2027-01-15 through 2027-05-15 monthly) are provisional planning
targets. They are SkyView's plans and do not assign framework delivery dates.

Important open intentions are [self-modeling #32](https://github.com/Rexus/SkyView/issues/32),
[architecture verification #41](https://github.com/Rexus/SkyView/issues/41),
[progressive templates #49](https://github.com/Rexus/SkyView/issues/49),
[native libraries #60](https://github.com/Rexus/SkyView/issues/60), and
[evidence lifecycle #84](https://github.com/Rexus/SkyView/issues/84).
They must not be presented as working framework/tool integrations.

[#93](https://github.com/Rexus/SkyView/issues/93) plans a public MIT-preserving transfer to CodeOOf
after v1.0, with separate authorization at transfer time. Preserve current canonical owner and
historical release identities until that transfer actually occurs.

## Inspection limits

- Files, branches, comparison, all issues, open PRs, recent releases, runs and live rulesets were read.
  Milestone collection access was rejected by the connector; milestone metadata came from issues.
- Active-branch run [47516852970](https://github.com/Rexus/SkyView/actions/runs/47516852970) was
  still running. Its preceding commit's run passed; this does not establish a pass for the head.
- [v0.9.0 release run](https://github.com/Rexus/SkyView/actions/runs/47290919215) reported success.
  This review did not independently replay its tests, signatures, downloads or attestations.
- Local SkyView at `127.0.0.1:8081` was not exercised. No consumer files, settings, statuses or issues
  were changed. No product source, detailed topology or proprietary assets were copied.
