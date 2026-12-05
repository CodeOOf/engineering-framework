# Adoption roadmap

This plan is incremental and has no invented due dates. The [generated roadmap table](../roadmap/README.md)
is derived from [versioned release intent](../roadmap/plan.json). Regenerate it with
`python3 tools/roadmap.py`; `--check` refuses a stale table. It visualizes dependencies and milestones,
not live completion. Hosted status visualization remains a later integration, coordinated with
[SkyView #102](https://github.com/Rexus/SkyView/issues/102).

## Increments

| Horizon | Milestone | Useful outcome |
| --- | --- | --- |
| Now | v0.1.0 | Private foundation, core/profiles/templates, real hosted backlog and verifiable candidate distribution |
| Next | v0.2.0 | One Nordverk slice, actual SkyView tool qualification and reviewed upgrade/rollback proof |
| Later | v0.3.0 | Approved public guidance distribution, bounded SkyView adoption, Homelab infrastructure and Eron software slices |

The foundation deliberately does not implement a general transformation engine, installer, model parser,
live roadmap synchronizer or project-wide migration. Shared interfaces and acceptance precede those tools.

## Project entry and exit

| Order | Project entry | Adopt first | Exit evidence and dependencies |
| --- | --- | --- | --- |
| 1 | Nordverk: native workflow already close to core | Systems + software, one existing contract | Locked baseline, one accepted model-to-implementation-to-evidence change; actual tool qualification and update proof |
| 2 | SkyView: protect tool semantics and local project policy | Core + software; relevant systems practices | Pin merged guidance, prove shared/local boundary, link existing tool work; approve any public disclosure first |
| 3 | Homelab: select intended engineering branch | Core + systems + infrastructure | Preserve provider CI adapter, separate site obligations and private inputs; do not assume feature work is accepted main |
| 4 | Eron: design-only canonical diagrams and schemas | Core + software | Preserve current specification, add governed work ownership; introduce native modeling only for a valuable authorized slice |

SkyView interface qualification can run before or alongside the Nordverk pilot; it is not blocked by
adopting framework guidance in SkyView itself. Public SkyView adoption is gated by external rights approval,
and therefore follows the public distribution decision. No project edits are authorized by this roadmap alone.

## Maintenance

After hosted creation, fill in each stable work ID's issue URL and freeze its bootstrap acceptance text.
Issues then own acceptance/discussion and native status. Update roadmap dependencies and milestone intent
through PRs, regenerating the table in the same change. At release, snapshot actual hosted state with its
capture time if required; do not label this planned table a live GitHub progress view.

Review after every pilot: remove rules that add no decision value, preserve essential correctness and
security, and promote only repeated project-independent practice. Keep product stacks and current site
state in their owning projects.
