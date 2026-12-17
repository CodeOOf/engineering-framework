# CodeOOf Engineering Framework

A reusable engineering method for systems, software and infrastructure projects. Start with one
change, connect accepted intent to implementation, and use current evidence to decide whether it is
ready. Adopt the parts that fit your project and preserve its established practices.

## Start here

- [Set up one project change](docs/quick-start.md), with a complete manual path and optional Codex adapter.
- Read the [common core](docs/core.md), then select the applicable [systems](profiles/systems.md),
  [software](profiles/software.md) or [infrastructure](profiles/infrastructure.md) profiles.
- Follow [versioned adoption and updates](docs/adoption.md); use [templates](templates/README.md)
  when a change needs a record.
- [Prove one adoption](docs/pilots.md) through a project-owned contract change and current checks.
- Try the [standalone example](examples/standalone/README.md) using synthetic data and project-owned checks.

No personal agent configuration, private repository, account credential or running modeling server is
required to use the framework. [SkyView](https://github.com/Rexus/SkyView) is a reference SysML v2 tool;
projects choose and qualify their own tools. The framework and SkyView remain independently usable.

From a source checkout, run the foundation checks in Linux with Python 3.11 or later:

```sh
python3 tools/check.py
```

## Maintenance and release

- [Unreleased guidance follow-up](docs/scoped-engineering-guidance.md) records scoped application and
  design-to-implementation additions outside the published v0.4.0 assets.

- [Governance](docs/governance.md), [verification](docs/verification.md) and
  [standards tailoring](docs/standards.md) define responsibilities, evidence and alignment limits.
- [Publication review](distribution/publication.md) covers the whole public source and selected exports.
- [Research summaries](docs/research/README.md), [roadmap](docs/roadmap.md) and
  [establishment record](docs/establishment.md) retain provenance and outstanding work.
- Published [v0.4.0](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.4.0):
  [acceptance](docs/releases/v0.4.0.md) and [publication receipt](release/v0.4.0/publication.json)
  record the connected-model method, verified assets and completed release gates.
- Published [v0.3.0](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.3.0), its
  [preparation record](docs/releases/v0.3.0.md), [v0.2.0 acceptance](docs/releases/v0.2.0.md),
  [v0.1.0 history](docs/releases/v0.1.0.md) and [changelog](CHANGELOG.md) distinguish release baselines
  from unreleased preparation.
- [Agent instructions](AGENTS.md), [contributing](CONTRIBUTING.md) and [security](SECURITY.md)
  cover work on this repository.

Original framework content in this tree is available under [MIT](LICENSE); retain its notice and
[third-party notices](THIRD_PARTY_NOTICES.md). See [rights and historical release terms](RIGHTS.md).
