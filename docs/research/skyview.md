# SkyView practice review

Public source review recorded 2026-12-05; this is a historical reference, not a current product audit
or an independently executed acceptance test. The reviewed main source was
`4e362c6193861f718708cecd30b8d4bfd583b672`. No product or consuming project was changed.

## Reusable practices

| Practice | Framework consequence |
| --- | --- |
| Native model meaning and saved presentation have separate owners | Preserve accepted semantics when a renderer lacks notation |
| Exact source, checker and standard-library locks | Bind every validation claim to its actual baseline |
| Parser, projection, source preservation and behavioral tests are distinct | An import or picture does not establish a running-system result |
| Failed artifacts and unsupported coverage stay visible | Report missing, blocked and stale criteria alongside passes |
| Repository entry points route to owned guidance | Keep the method self-contained and optional adapters explicit |

The [systems profile](../../profiles/systems.md) consolidates these practices. SkyView remains an
independent general-purpose tool; its users and contributors do not need this framework or any
particular personal agent setup.

## Public source references

1. [Repository layout at the inspected pin](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/docs/repository-layout.md).
2. [Architecture entry point](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/architecture/README.md).
3. [Agent instructions](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/AGENTS.md).
4. [Standards and validation guidance](https://github.com/Rexus/SkyView/blob/4e362c6193861f718708cecd30b8d4bfd583b672/docs/standards.md).

These support process observations only. The optional newer source-candidate experiment has its own
[exact tool baseline and qualification boundary](sysmod-v020-qualification.md).
