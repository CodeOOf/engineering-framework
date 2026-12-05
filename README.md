# CodeOOf Engineering Framework

Shared engineering practices for small, architecture-led systems, software and infrastructure projects.
The framework keeps accepted intent, implementation, change decisions and verification connected while
allowing each project to choose its own architecture, tools and release cadence.

## Start here

1. Read the [common core](docs/core.md) and choose the applicable
   [systems](profiles/systems.md), [software](profiles/software.md) or
   [infrastructure](profiles/infrastructure.md) additions. Profiles can be combined.
2. Follow [adoption and distribution](docs/adoption.md) for a bounded, versioned project baseline.
3. Use the [templates](templates/README.md) for the next real engineering change.

From a checkout, run the foundation checks in Linux with Python 3.11 or later; no packages are needed:

```sh
python3 tools/check.py
```

[Governance](docs/governance.md) defines backlog and release ownership;
[verification](docs/verification.md) defines evidence and completion.
[Standards tailoring](docs/standards.md) records the source editions and limits of alignment.

## Maintainer paths

- [Research and consolidation](docs/research/README.md): inspected project practices and unresolved differences.
- [Adoption roadmap](docs/roadmap.md): capabilities, increments and project exit criteria.
- [v0.1.0 acceptance](docs/releases/v0.1.0.md): first release scope, gates and publication evidence.
- [Changelog](CHANGELOG.md): unreleased and published changes.
- [Establishment record](docs/establishment.md): actual local/hosted state and access blockers.
- [Agent instructions](AGENTS.md), [contributing](CONTRIBUTING.md),
  [security](SECURITY.md) and [rights](RIGHTS.md).

This repository is intended to remain private. Public distributions need an explicit, reviewed rights
grant and sanitized file selection. No standards compliance or consumer adoption is implied by this foundation.
