# Third-party notices

CodeOOf's original framework content is licensed under [MIT](LICENSE). Third-party works and
consuming projects retain their own ownership and terms.

## SYSMOD source candidates

The qualification patches under `qualification/sysmod-v5/candidates/` derive from
[MBSE4U/sysmod-sysmlv2](https://github.com/MBSE4U/sysmod-sysmlv2), release 5.1.8 at commit
`34866a076ec17e7afc4607854562b041160b7226`.
The corresponding Apache-2.0 license is retained beside each patch. Existing copyright/source
notices are preserved; reconstructed modified files carry modification notices. These source
candidates are qualification artifacts, not bundled dependencies or an approved consumer upgrade.
The source repository retains a public qualification summary in `docs/research/sysmod-v5.md`; it is not part of the guidance payload.

When reconstructing or redistributing those files, retain their Apache-2.0 license and applicable
source/NOTICE material. The framework's MIT license does not replace those obligations.

## Referenced methods, standards and tools

SYSMOD books, method descriptions, websites and AI prompts are not included in the guidance payload.
ISO/IEC/IEEE, OMG and NIST documents are referenced in the [standards register](docs/standards.md),
not relicensed or reproduced. Their availability and rights are independent of this framework.

[SkyView](https://github.com/Rexus/SkyView) is a separately owned reference modeling tool.
Its code and dependencies retain their own licenses. It is not required to run the foundation
checks or the standalone adoption rehearsal.

The official actions/checkout action is referenced by immutable revision in CI; see
[dependency intake](RIGHTS.md#component-intake). It is not redistributed in guidance archives.
