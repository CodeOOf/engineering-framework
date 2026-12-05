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

This section's adoption track concerns an optional SkyView maintainer workflow, coordinated by
[EF-009 / #11](https://github.com/CodeOOf/engineering-framework/issues/11). It does not impose CodeOOf's
method or personal agent guidance on SkyView users, contributors, builds or runtime. See the owning
[method and tool boundary](adoption.md#method-agent-guidance-and-tool-independence).
The maintainer's personal Codex instructions already belong to `Rexus/codex-guidance`; using them while
working on SkyView does not require copying the framework into the public product repository.
The following snapshot-adoption steps apply only if that separate maintainer option is chosen.
Read-only inspection on 2026-12-05 verified public SkyView `main` at
[`824d4ba6e0c64e299f6165d974920c3d0d355e5b`](https://github.com/Rexus/SkyView/commit/824d4ba6e0c64e299f6165d974920c3d0d355e5b),
with `.version` = `v0.10.1`. Its dirty local `fix/103-model-diagram-first-open` checkout is separate
active work; preserve it and recheck merged main when adoption is authorized.

| Step | Work and expected result | Owning issue |
| --- | --- | --- |
| 1. Review the optional public snapshot | If framework content will be copied into public SkyView, approve an exact sanitized selection, provenance, scoped license/notices and public CI independence. Independently authored SkyView instructions are a separate project choice. Private v0.1.0 permission does not authorize publishing its bundle. | [EF-013 / #10](https://github.com/CodeOOf/engineering-framework/issues/10) |
| 2. Qualify the tool interface | Pin actual app/parser/language/library identities and model inputs. On one authorized project, prove full native validation, populated selected views, repeated publication and a contract change through consumers. Report source preservation, semantic support, layout fidelity and implemented verification separately. This can proceed independently of public guidance adoption. | [EF-007 / #7](https://github.com/CodeOOf/engineering-framework/issues/7) |
| 3. Prove safe baseline changes | Use synthetic repositories for repeat no-op, modified/deleted-file refusal, source/hash mismatch and lock-only drift refusal, protected inputs, interruption recovery and reviewed rollback. Add no updater until justified. | [EF-012 / #8](https://github.com/CodeOOf/engineering-framework/issues/8) |
| 4. Prepare an optional maintainer-guidance PR | Choose core + software, with systems practices only for the chosen modeled slice. Use a short root agent pointer, project-owned adoption record and immutable source/hash/rights lock. Keep project extensions and native tool policy outside managed files. | [EF-009 / #11](https://github.com/CodeOOf/engineering-framework/issues/11) |
| 5. Accept the selected maintainer workflow | Review the exact public diff and guidance entry points, run affected local/PR checks, prove drift refusal and reviewed rollback, and record owner acceptance. Adoption is complete only for the accepted slice with current evidence. | SkyView-owned adoption PR, linked from #11 |

Use the released framework source `0418b8405516755d13ee821f2a63c705f3bf665d` and verified hashes as the
private provenance baseline for this assessment. Any approved public derivative needs its own exact
selection, grant and hashes. Never fetch this private repository with a token from public SkyView CI.

Retain SkyView's existing `.version`, `deployment/release/version.py`,
[version workflow](https://github.com/Rexus/SkyView/blob/824d4ba6e0c64e299f6165d974920c3d0d355e5b/.github/workflows/version-main.yml),
[release workflow](https://github.com/Rexus/SkyView/blob/824d4ba6e0c64e299f6165d974920c3d0d355e5b/.github/workflows/release.yml)
and [maintainer release guide](https://github.com/Rexus/SkyView/blob/824d4ba6e0c64e299f6165d974920c3d0d355e5b/docs/maintainer-releases.md).
Its signed version PRs, tag/release automation and native GitHub lifecycle remain project-owned.
The framework's manual release controls and `VERSION` file do not replace SkyView's delivery policy.

For documentation-only adoption, review links/anchors, agent-entry reachability and the normal PR gate.
Retain applicable `check`, `pendulum` and `sysml` jobs. A modeled/tool qualification slice additionally
needs the project's complete native validation, selected-view review and affected architecture/consumer
tests in Linux. Changing release automation would require its existing release tests as well; this
outline does not change automation or claim those checks ran.

Keep [SkyView #102](https://github.com/Rexus/SkyView/issues/102),
[architecture verification #41](https://github.com/Rexus/SkyView/issues/41),
[templates #49](https://github.com/Rexus/SkyView/issues/49),
[native libraries #60](https://github.com/Rexus/SkyView/issues/60) and
[evidence lifecycle #84](https://github.com/Rexus/SkyView/issues/84) in their owning backlog.
This sequence coordinates framework acceptance; it does not duplicate product implementation or close
consumer issues. Nordverk remains the first planned private adoption pilot; this SkyView outline does
not silently reorder the milestone dependencies or authorize consumer changes.

## Maintenance

After hosted creation, fill in each stable work ID's issue URL and freeze its bootstrap acceptance text.
Issues then own acceptance/discussion and native status. Update roadmap dependencies and milestone intent
through PRs, regenerating the table in the same change. At release, snapshot actual hosted state with its
capture time if required; do not label this planned table a live GitHub progress view.

Review after every pilot: remove rules that add no decision value, preserve essential correctness and
security, and promote only repeated project-independent practice. Keep product stacks and current site
state in their owning projects.
