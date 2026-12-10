# CodeOOf Engineering Framework

The CodeOOf way of working for small systems, software and infrastructure projects. Start with one
change, connect the design to implementation, and use current checks to decide whether it is ready.
[SkyView](https://github.com/Rexus/SkyView) is the reference tool for SysML v2 architecture.

## Start here

- [Set up one project change](docs/quick-start.md) with a short manual path, a repository layout and
  an optional Codex skill.
- Read the [common core](docs/core.md) and choose the applicable [systems](profiles/systems.md),
  [software](profiles/software.md) or [infrastructure](profiles/infrastructure.md) profiles.
- Use [templates](templates/README.md) when a change needs a record.
- For the authorized private edition, follow [private adoption and distribution](docs/adoption.md).

From a checkout, run the foundation checks in Linux with Python 3.11 or later; no packages are needed:

```sh
python3 tools/check.py
```

[Governance](docs/governance.md) defines backlog and release ownership;
[verification](docs/verification.md) defines evidence and completion.
[Standards tailoring](docs/standards.md) records the source editions and limits of alignment.

## Maintainer paths

- [Public preview review](distribution/publication.md) describes the candidate and approval path.
- [Research and consolidation](docs/research/README.md): inspected project practices and unresolved differences.
- [Adoption roadmap](docs/roadmap.md): capabilities, increments and project exit criteria.
- [v0.1.0 acceptance](docs/releases/v0.1.0.md): first release scope, gates and publication evidence.
- [Changelog](CHANGELOG.md): unreleased and published changes.
- [Establishment record](docs/establishment.md): actual local/hosted state and access blockers.
- [Agent instructions](AGENTS.md), [contributing](CONTRIBUTING.md),
  [security](SECURITY.md) and [rights](RIGHTS.md).

This checkout holds private research and maintenance records. A public edition requires a selected
source snapshot and the rights owner's approval.
