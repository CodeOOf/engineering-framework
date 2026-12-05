# Adoption roadmap

This plan is incremental and has no invented due dates. The [generated roadmap table](../roadmap/README.md)
is derived from [versioned release intent](../roadmap/plan.json). Regenerate it with
`python3 tools/roadmap.py`; `--check` refuses a stale table. It visualizes dependencies and milestones,
not live completion. Hosted status visualization remains a later integration, coordinated with
[SkyView #102](https://github.com/Rexus/SkyView/issues/102).

## Contents

- [Increments](#increments)
- [Project entry and exit](#project-entry-and-exit)
- [SkyView adoption next steps](#skyview-adoption-next-steps)
- [Maintenance](#maintenance)

## Increments

| Horizon | Milestone | Useful outcome |
| --- | --- | --- |
| Released | v0.1.0 | Published private foundation; signed source/tag, tag CI and all four asset hashes verified |
| Next | v0.2.0 | One Nordverk slice, actual SkyView tool qualification and reviewed upgrade/rollback proof |
| Later | v0.3.0 | Approved public guidance distribution, optional SkyView maintainer guidance, Homelab infrastructure and Eron software slices |

The foundation deliberately does not implement a general transformation engine, installer, model parser,
live roadmap synchronizer or project-wide migration. Shared interfaces and acceptance precede those tools.

## Project entry and exit

| Order | Project entry | Adopt first | Exit evidence and dependencies |
| --- | --- | --- | --- |
| 1 | Nordverk: native workflow already close to core | Systems + software, one existing contract | Locked baseline, one accepted model-to-implementation-to-evidence change; actual tool qualification and update proof |
| 2 | SkyView maintainer workflow, if separately chosen | Optional core + software for repository maintenance | Preserve tool independence and public maintainer policy; pin/distribute framework content only after authorization |
| 3 | Homelab: select intended engineering branch | Core + systems + infrastructure | Preserve provider CI adapter, separate site obligations and private inputs; do not assume feature work is accepted main |
| 4 | Eron: design-only canonical diagrams and schemas | Core + software | Preserve current specification, add governed work ownership; introduce native modeling only for a valuable authorized slice |

SkyView interface qualification can run before or alongside the Nordverk pilot, independently of
adopting guidance in SkyView. Only a proposed public copy of framework content needs its distribution
rights decision. SkyView itself remains available to other engineers and companies with their own
methods and agents. No project edits are authorized by this roadmap alone.

## SkyView adoption next steps

SkyView remains an independent general-purpose engineering tool. CodeOOf's framework is an optional
company method; `Rexus/codex-guidance` owns the maintainer's personal Codex preferences across projects.
See the [method and tool boundary](adoption.md#method-agent-guidance-and-tool-independence).
Keeping existing personal or independently authored SkyView instructions, without a framework snapshot
in the public repository, is a valid maintainer decision. No SkyView change is authorized by this plan.

The backlog separates these tracks:

| Track | Work and completion boundary | Owning issue |
| --- | --- | --- |
| Tool qualification | Evaluate SkyView's native model/view interfaces against CodeOOf project needs: pin app/parser/language/library identities and inputs, prove full native validation, populated selected views, repeated publication and a contract change through consumers. Report source preservation, semantic support, layout fidelity and implemented verification separately. This does not depend on adopting guidance in SkyView. | [EF-007 / #7](https://github.com/CodeOOf/engineering-framework/issues/7) |
| Optional maintainer decision | Record whether and where SkyView maintainers choose framework guidance. A documented no-snapshot choice can complete this decision without a consumer PR. Its sole unconditional framework prerequisite is the released foundation EF-001. Tool qualification remains separate. | [EF-009 / #11](https://github.com/CodeOOf/engineering-framework/issues/11) |
| Managed snapshot proof | Prove repeat no-op, modified/deleted-file refusal, source/hash mismatch and lock-only drift refusal, protected inputs, interruption recovery and reviewed rollback. This gates a maintainer option only when a managed framework snapshot is chosen. It remains required for managed snapshots in other adopting projects. | [EF-012 / #8](https://github.com/CodeOOf/engineering-framework/issues/8) |
| Public framework distribution | Approve exact files, provenance, scoped license/notices and public CI independence when framework content will be publicly copied/distributed. Independently authored SkyView instructions and normal tool use do not require this grant. | [EF-013 / #10](https://github.com/CodeOOf/engineering-framework/issues/10) |

For the optional maintainer decision:

1. Record the owner's choice and bounded scope. Existing personal/project guidance is a valid choice;
   using personal Codex preferences while maintaining SkyView requires no framework copy in its repository.
2. If repository changes are chosen, obtain separate authorization, select a freshly verified merged
   SkyView baseline and review the exact proposed diff. Preserve active branches and unrelated work.
3. If a managed snapshot is selected, choose relevant core/profiles for that maintainer scope, pin the
   release/full source/hash/rights lock, retain project extensions and satisfy the snapshot proof above.
   If actual framework content will be public, satisfy the public grant above before disclosure.
4. Verify the chosen option. Repository changes need affected local/PR checks and owner acceptance
   through SkyView's existing signed workflow. A no-snapshot decision records why consumer changes,
   managed-file checks and public distribution are not applicable; it claims no tool qualification.

For a selected framework snapshot, the released source is
`0418b8405516755d13ee821f2a63c705f3bf665d`; verify its released hashes. Any approved public derivative
needs its own exact selection, grant and hashes. Public SkyView builds, runtime and CI must remain
independent of private framework/personal-guidance access. Neither optional guidance nor its distribution
work is a prerequisite for general SkyView use or the independent qualification track.

Read-only inspection on 2026-12-05 used SkyView main
[`824d4ba6e0c64e299f6165d974920c3d0d355e5b`](https://github.com/Rexus/SkyView/commit/824d4ba6e0c64e299f6165d974920c3d0d355e5b)
as a historical policy reference. Recheck merged main only when a consumer change is authorized.
Retain SkyView's project-owned `.version`, `deployment/release/version.py`,
[version workflow](https://github.com/Rexus/SkyView/blob/824d4ba6e0c64e299f6165d974920c3d0d355e5b/.github/workflows/version-main.yml),
[release workflow](https://github.com/Rexus/SkyView/blob/824d4ba6e0c64e299f6165d974920c3d0d355e5b/.github/workflows/release.yml)
and [maintainer release guide](https://github.com/Rexus/SkyView/blob/824d4ba6e0c64e299f6165d974920c3d0d355e5b/docs/maintainer-releases.md).
The framework's manual controls and `VERSION` file do not replace SkyView's delivery policy.

Documentation changes need link/anchor and agent-entry review plus normal PR checks. Modeled or tool
changes need the applicable native validation, selected-view review and affected architecture/consumer
tests in Linux. Keep these verification obligations scoped to the actual change; this backlog update
runs no SkyView checks and claims no consumer acceptance.

Keep [SkyView #102](https://github.com/Rexus/SkyView/issues/102),
[architecture verification #41](https://github.com/Rexus/SkyView/issues/41),
[templates #49](https://github.com/Rexus/SkyView/issues/49),
[native libraries #60](https://github.com/Rexus/SkyView/issues/60) and
[evidence lifecycle #84](https://github.com/Rexus/SkyView/issues/84) in their owning backlog.
This framework plan does not duplicate or close product work. Nordverk remains the first planned private
adoption pilot; its qualification/snapshot dependencies remain unchanged. The frozen bootstrap acceptance
bodies are historical seeds; hosted issues own current acceptance and the plan owns current release intent.

## Maintenance

After hosted creation, fill in each stable work ID's issue URL and freeze its bootstrap acceptance text.
Issues then own acceptance/discussion and native status. Update roadmap dependencies and milestone intent
through PRs, regenerating the table in the same change. At release, snapshot actual hosted state with its
capture time if required; do not label this planned table a live GitHub progress view.

Review after every pilot: remove rules that add no decision value, preserve essential correctness and
security, and promote only repeated project-independent practice. Keep product stacks and current site
state in their owning projects.
