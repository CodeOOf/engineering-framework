# Adoption roadmap

The [generated roadmap table](../roadmap/README.md) follows
[versioned release intent](../roadmap/plan.json). Regenerate it with
`python3 tools/roadmap.py`; `--check` refuses a stale table. Hosted issue Status and milestone
completion remain GitHub-owned. This plan has no invented due dates.

## Contents

- [Release increments](#release-increments)
- [Public v0.2.0 scope decision](#public-v020-scope-decision)
- [v0.3.0 scope decisions](#v030-scope-decisions)
- [v0.4.0 connected-model release](#v040-connected-model-release)
- [v0.5.0 scoped-guidance preparation](#v050-scoped-guidance-preparation)
- [Bounded outcomes and deferred scope](#bounded-outcomes-and-deferred-scope)
- [Maintenance](#maintenance)

## Release increments

| Horizon | Milestone | Outcome |
| --- | --- | --- |
| Historical | v0.1.0 | Original private foundation; immutable source/tag and release evidence |
| Released | v0.2.0 | Standalone public MIT framework, native modeling guidance, portable adoption and synthetic update/rollback evidence |
| Released | v0.3.0 | Bounded tool and software reuse; accepted infrastructure source-copy tailoring with explicit limits |
| Released | v0.4.0 | One coherent semantic model per system, authoritative reuse and meaningful connectivity/impact checks |
| Preparing, unreleased | v0.5.0 | Scoped application, obligation-led review and complete design-to-delivery paths |

## Public v0.2.0 scope decision

On 2026-12-10 the owner requested a public, independently usable framework and authorized completing
the proposed public cleanup and release preparation. The owner separately approved MIT for original
framework content. [The acceptance record](releases/v0.2.0.md) records the completed release gates
and links the verified publication receipt.

This explicitly replaces the former consumer-specific **First qualified adoption** release scope.
That pilot and the missing native view execution evidence are not relabeled complete. They remain
separate open follow-ups; no consuming project is changed by this decision.

The new slice proves public guidance adoption without personal skills, private repositories,
credentials or a modeling server. The [standalone example](../examples/standalone/README.md) exercises
project-owned behavior and the reviewed manual snapshot procedure. It is not a general installer
qualification, a real consumer pilot or a native SysML execution claim.

[EF-014 / #14](https://github.com/CodeOOf/engineering-framework/issues/14) owns the reusable
[native modeling guidance](native-mbse.md) and bounded optional-library investigation.
The [public qualification summary](research/sysmod-v5.md) retains the unchanged upstream failures,
separate corrected-source static pass and all remaining view/execution limitations.
The library is optional and is not included in guidance bundles.

## v0.3.0 scope decisions

The [acceptance record](releases/v0.3.0.md) owns release readiness. The owner accepted #7's bounded
split: official SkyView workbench/Properties/ZIP publication and actual numerical consumer, plus a
separate derived native procedure. Original strict failures and unsupported scope remain visible;
no experimental checker becomes a default or product dependency.

For #9, the accepted outcome is a bounded first implementation of existing intent with an explicit
task-local guidance record. No new native contract revision or persistent snapshot is claimed.
#13 retains its accepted local software scope. #11 retains independent maintainer guidance without
a managed snapshot.

On 2026-12-12 the owner accepted #12's successful frozen real-project source-copy policy revision,
denial and restoration gate, its bounded assessment and the separate exact anonymous disclosure.
Owning-checkout application is deferred, not equated with the copy's success. Applicable site and
deployment obligations remain project-owned and uncovered here. The accepted bounded
[compatibility and maintenance record](releases/v0.3.0-compatibility.md) retains those limits.

The release was [published on 2026-12-12](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.3.0).
Its immutable preparation record and release assets retain the accepted scope and final evidence;
later method proposals do not change that baseline.

## v0.4.0 connected-model release

[EF-017 / #27](https://github.com/CodeOOf/engineering-framework/issues/27) owns the completed
connected-model increment under Architecture and model contracts. The
[v0.4.0 acceptance record](releases/v0.4.0.md) retains bounded native and presentation-independence
qualification, compatible layouts and explicit limits.

[v0.4.0](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.4.0) was published
2026-12-16 from `f48f374b01701aeac73f536c7abb2656ac60f569`. Its
[publication receipt](../release/v0.4.0/publication.json) records verified source/tag signatures,
exact Linux CI, reproducible final assets and fresh anonymous download hashes.
[Milestone 4](https://github.com/CodeOOf/engineering-framework/milestone/4) is closed; its sole
issue #27 is closed as completed with native Status Done and zero directly queried open issues.

Hosted tracking was created after publication to reconcile the existing EF-017 plan, not to
imply earlier hosted coverage. PR #22 remains separate. Existing consumer and task pins retain
precedence; no migration or adoption is performed by this release or closeout.

## v0.5.0 scoped-guidance preparation

EF-018 in the [versioned plan](../roadmap/plan.json) packages the merged
[scoped guidance](scoped-engineering-guidance.md). [PR #22](https://github.com/CodeOOf/engineering-framework/pull/22)
was signed-squash integrated as `ea1df79f3c40f0dee2df9fbcf581ea4113ba3e8d`; its exact main CI passed.
The [v0.5.0 acceptance record](releases/v0.5.0.md) owns preparation and remaining release gates.

The intended version is `0.5.0`; no v0.5.0 publication is claimed. This preparation creates no
hosted issue or milestone. Existing accepted pins, v0.4.0 refs/assets and consumer layouts remain
unchanged. New scope-selection and coverage obligations do not broaden previous native qualification.

## Bounded outcomes and deferred scope

The [v0.3.0 preparation record](releases/v0.3.0.md) and
[release work #20](https://github.com/CodeOOf/engineering-framework/issues/20) retain that increment's
history. Use the [pilot workflow](pilots.md) for each separately authorized project change.
Existing synthetic evidence does not establish a broader real-project outcome.

- [Tool qualification / #7](https://github.com/CodeOOf/engineering-framework/issues/7):
  owner-accepted bounded reference scope; original strict failures and unsupported execution remain distinct.
- [Implementation pilot / #9](https://github.com/CodeOOf/engineering-framework/issues/9):
  accepted first implementation of existing intent, task-local guidance and unchanged dependencies; no native contract revision claimed.
- [Infrastructure pilot / #12](https://github.com/CodeOOf/engineering-framework/issues/12):
  accepted source-copy tailoring and exact anonymous disclosure; owning application remains deferred and site obligations remain distinct.
- [Software pilot / #13](https://github.com/CodeOOf/engineering-framework/issues/13):
  completed bounded local software scope; broader web/hosted/deployment outcomes are not inferred.
- [Optional maintainer adoption / #11](https://github.com/CodeOOf/engineering-framework/issues/11):
  completed decision to retain existing self-contained guidance; no managed snapshot or product dependency.

The completed [manual snapshot safety scope / #8](https://github.com/CodeOOf/engineering-framework/issues/8)
is limited to its 19 declared rehearsal cases. Automation needs separate justification and qualification.

SkyView remains a general-purpose tool for other organizations and methods. Generic tool improvements
stay in its backlog, including [native viewpoints #51](https://github.com/Rexus/SkyView/issues/51),
[context/actor support #137](https://github.com/Rexus/SkyView/issues/137) and
[capability coverage #95](https://github.com/Rexus/SkyView/issues/95). Framework acceptance cannot
substitute for those products' missing implementation or evidence.

## Maintenance

Keep stable work IDs and issue links. Review supported profiles, tools, standards status, rights and
consumer compatibility before a minor release. Record conflicts, limits and maintenance cost from
authorized pilots without publishing nonpublic source material. New consumer adoption remains a
reviewed, project-owned change.
