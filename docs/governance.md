# Work, change and configuration governance

## Contents

- [Responsibilities](#responsibilities)
- [Backlog and roadmap](#backlog-and-roadmap)
- [Change and release](#change-and-release)

## Responsibilities

The human owner accepts material architecture changes, unresolved trade-offs, risk/rights exceptions,
external disclosure and releases.
An agent investigates, proposes, implements and verifies authorized changes, keeping limitations visible.
The reviewer checks evidence against accepted intent; one engineer may perform both human roles with
explicit acceptance. CI enforces selected repeatable checks and does not become design authority.

## Backlog and roadmap

GitHub Issues owns work. Capability labels classify outcomes; they are not lifecycle status. Use native
issue types and parent/sub-issues when available; otherwise use a stable capability label and parent
issue link. Do not build a parallel task database just to reproduce those relationships.

Use native issue Status when enabled: Backlog, Ready, In progress, In review and Done, mapped to actual
available values. Otherwise configure one native GitHub Projects Status field and record that fallback.
Verify available fields before writing; never call an ordinary label native status. Set In progress
before implementation, In review when the pushed result is reviewable and its in-scope criteria met,
and Done after accepted integration. Draft incomplete work stays In progress. A blocked reason is
recorded in the issue without converting it to Done. Keep closed/not-planned distinct from completed.

Milestones group release acceptance. An issue contains outcome, scope, criteria, evidence and dependencies;
a PR uses `Fixes #N` only for fully delivered scope and `Refs #N` otherwise. Link external consumer issues
without closing or modifying them from framework work.

[The roadmap](roadmap.md) links a small dependency graph to hosted issues and milestones. Git owns
release intent and dependencies; native status, issue state and actual milestone progress come from
GitHub when visualized. A generated snapshot records its capture time and source revision and is not
an independently editable backlog. Do not invent dates: use Now/Next/Later or dates supported by a plan.

The bootstrap issue bodies in `roadmap/plan.json` are a one-time creation seed. Once hosted, update
acceptance and discussion in issues, populate the seed's issue URLs, and freeze its original bodies.
Only dependency/release-intent changes remain authored in the roadmap. Re-running bootstrap must
find existing stable work IDs before creating anything; never blindly duplicate the seed.

## Change and release

Use short-lived branches and focused PRs. Review affected contracts, dependents, data/configuration
migrations, rollback and operations. Record material alternatives and review triggers in a decision
record. Preserve signing policy and the project's human commit/push handoff. Do not force-update shared
baselines or let generators commit authored source automatically without a project-specific decision.

Proposed hosted controls for this repository: private visibility; PR integration to `main`; required
`foundation` check; resolved review discussions; no force pushes/deletion; signed commits compatible with
the configured signing workflow. Require owner acceptance, without a second-human approval quota.
These are desired controls, not claims that GitHub has enabled them. Plan/permission limits must be
recorded with the actual fallback. Restrict release creation and prevent moved/deleted version tags.

`VERSION` owns the intended release version; `CHANGELOG.md` has a matching version heading. The
foundation gate rejects disagreement and release-tag/version mismatch. It never writes commits or tags.

Framework releases use `vMAJOR.MINOR.PATCH`; pre-1.0 minor changes may break adoption contracts and require
explicit migration notes. Patch changes preserve the declared consumption contract. A tag names an
immutable reviewed commit, not a floating branch. Keep full commit and bundle hashes in the consumer lock.

A release requires its acceptance record, changelog, rights/export review, locally passing and hosted
checks, tag/signature verification and a reproducible distribution manifest. Record supported profiles,
known limitations and upgrade/rollback instructions. Consumer updates remain independent reviewed PRs;
releasing the framework never automatically updates consumers. See [v0.1.0](releases/v0.1.0.md).
