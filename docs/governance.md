# Work, change and configuration governance

## Contents

- [Responsibilities](#responsibilities)
- [Backlog and roadmap](#backlog-and-roadmap)
- [Change and release](#change-and-release)

## Responsibilities

The human owner accepts material architecture changes, risk/rights exceptions, external disclosure
and releases. Agents implement and verify authorized work while exposing limitations. CI enforces
repeatable checks and does not become design authority. One engineer may hold several roles.

The method is owned here. Each adopting project owns its intent, extensions, implementation and
evidence. Personal agent preferences and tool products remain independently owned.

## Backlog and roadmap

GitHub Issues owns work. Capability labels classify outcomes; they are not lifecycle status.
Use native issue types and parent/sub-issues when available; otherwise use stable work IDs and links.
Use native issue Status when enabled, or one explicitly recorded Projects Status fallback.
Verify the actual fields before updates. In progress means implementation is underway; In review
requires a pushed reviewable result with its in-scope criteria met; Done follows accepted integration.
Keep incomplete or blocked work open with its reason. Do not equate issue state with technical proof.

Milestones group release acceptance. A PR uses `Fixes #N` only for fully delivered scope and
`Refs #N` otherwise. Do not close or modify a consumer's work from framework maintenance.
The [roadmap](roadmap.md) owns versioned release intent; GitHub owns actual issue/milestone state.
Generated tables identify their source and are not an editable second backlog.

`roadmap/plan.json` retains stable IDs and original foundation intent. Hosted issues own ongoing
acceptance. Public transition may redact nonpublic seed descriptions and explicitly revise future
release intent; preserve the owner-held originals rather than publish private detail.
Record the scope change and its consequences. Bootstrap must find existing IDs before creation.

## Change and release

Use short-lived branches and focused PRs. Review affected contracts, dependents, compatibility,
rollback and operating paths. Preserve project signing and human commit/push handoff. Do not
force-update shared baselines or let generators commit authored source automatically.

Desired hosted controls are public visibility; PR integration to `main`; required `foundation`;
resolved discussions; no force pushes/deletion; and signed commits compatible with the configured
workflow. Owner acceptance does not require a second-human quota. These are desired controls,
not a claim that every rule is active. Record actual hosted settings and any accepted fallback.

`VERSION` owns the intended release version; `CHANGELOG.md` must have a matching heading.
The foundation gate rejects version/tag mismatch and never writes a commit or tag.
A prepared version is not a published release.

Releases use `vMAJOR.MINOR.PATCH`. Pre-1.0 minor changes may break adoption contracts and require
migration notes; patches preserve the declared consumption contract. A tag names an immutable
reviewed commit. Keep full commit and bundle hashes in the consumer lock.

A release needs its acceptance record, changelog, rights/source review, local and exact-revision
hosted checks, source/tag signature verification and reproducible distribution evidence.
Historical disclosure clearance is separate from current-tree publication checks.
Keep any unresolved required decision visible before release approval.

See current [v0.5.0 preparation and acceptance](releases/v0.5.0.md), published
[v0.4.0 acceptance and publication](releases/v0.4.0.md), and the historical
[v0.3.0 preparation record](releases/v0.3.0.md),
[v0.2.0 acceptance and migration](releases/v0.2.0.md) and the historical
[v0.1.0 record](releases/v0.1.0.md). A framework release does not update consumers.
