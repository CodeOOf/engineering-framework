# Homelab practice review

Public source review recorded 2026-12-05. The inspected engineering source was
`f69366a60e9c97d07e34c0b159f9cf1ca28b3915`, distinct from the then-minimal default branch.
This is a historical process review; no consumer checks were rerun and no project was modified.

## Reusable practices

| Practice | Framework consequence |
| --- | --- |
| Native models own accepted intent; outputs and observations have separate owners | Preserve source authority across transformations |
| Results bind to material inputs and the newest attempt | Do not fall back to an older passing result after drift or failure |
| The same gate runs locally and in CI | Keep provider adapters project-specific and record unperformed hosted checks |
| Managed file provenance and conflict refusal | Review snapshots and hashes before applying an update |
| Operational inputs remain separately owned | Use synthetic examples in reusable public guidance |
| Decisions retain rationale and review triggers | Carry accepted and superseded history without making topology universal |

The [adoption contract](../adoption.md) applies these principles through a manual reviewed snapshot.
This review does not qualify an installer, updater, operational deployment or hosting-provider migration.

## Public source references

1. [Inspected source commit](https://github.com/Rexus/homelab/commit/f69366a60e9c97d07e34c0b159f9cf1ca28b3915).
2. [Model-development workflow](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/model-change-workflow.md).
3. [Requirement reporting](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/requirement-reporting.md).
4. [Generated repository ownership and licensing](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/generated-repositories.md).

No deployment topology, private operating inputs or project implementation is copied into the framework.
