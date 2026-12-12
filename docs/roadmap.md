# Adoption roadmap

The [generated roadmap table](../roadmap/README.md) follows
[versioned release intent](../roadmap/plan.json). Regenerate it with
`python3 tools/roadmap.py`; `--check` refuses a stale table. Hosted issue Status and milestone
completion remain GitHub-owned. This plan has no invented due dates.

## Contents

- [Release increments](#release-increments)
- [Public v0.2.0 scope decision](#public-v020-scope-decision)
- [Independent follow-up work](#independent-follow-up-work)
- [Maintenance](#maintenance)

## Release increments

| Horizon | Milestone | Outcome |
| --- | --- | --- |
| Historical | v0.1.0 | Original private foundation; immutable source/tag and release evidence |
| Released | v0.2.0 | Standalone public MIT framework, native modeling guidance, portable adoption and synthetic update/rollback evidence |
| In preparation | v0.3.0 | Separately authorized implementation pilots, broader tool/view qualification and cross-domain reuse |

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

## Independent follow-up work

The [v0.3.0 acceptance record](releases/v0.3.0.md) owns the current preparation gates;
[release preparation #20](https://github.com/CodeOOf/engineering-framework/issues/20) tracks completion.
Use the [pilot workflow](pilots.md) for each separately authorized project change. Existing
v0.2.0 synthetic evidence does not complete these real-project outcomes.

- [Tool qualification / #7](https://github.com/CodeOOf/engineering-framework/issues/7):
  actual selected model/view, classification, exchange and implemented behavior evidence.
- [Implementation pilot / #9](https://github.com/CodeOOf/engineering-framework/issues/9):
  separately authorized adoption carrying an accepted contract through implementation and checks.
- [Infrastructure pilot / #12](https://github.com/CodeOOf/engineering-framework/issues/12):
  an authorized operational contract change, with isolated and applicable site evidence kept distinct.
- [Software pilot / #13](https://github.com/CodeOOf/engineering-framework/issues/13):
  a bounded accepted contract carried through its owning implementation, callers and current checks.
- [Optional maintainer adoption / #11](https://github.com/CodeOOf/engineering-framework/issues/11):
  an independent tool's contributors choose their own workflow. Adoption is never a product dependency.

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
