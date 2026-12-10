# Optional library qualification boundary

Recorded 2026-12-10 for `sysmod-5.1.8-codeoof-native-002`.
**The two implemented static gates pass. Complete library, viewpoint execution and runtime
qualification remain incomplete.** The standalone public framework does not require this library.

## Verified static result

The [candidate manifest](../../qualification/sysmod-v5/candidates/native-002/manifest.json),
[public summary](../../qualification/sysmod-v5/attempt-005.json) and
[machine-readable boundary](../../qualification/sysmod-v5/v0.2.0-verdict.json) identify exact
sources, patches, tools and report hashes. These are sanitized summaries with new identities,
not original raw reports. No checks were rerun for this publication cleanup.

| Recorded independent check | Actual result |
| --- | --- |
| Pilot 0.59.0, formal 2026-04, complete three-file closure, CheckMode.ALL | Passed in 93.918 seconds: zero errors, 17 warnings |
| Full SkyView lint from exact source 408ccca, same three files | Passed in 91.848 seconds: zero errors, 17 warnings, no library findings |
| Separate run comparison | Both raw reports matched independently produced application-side reports |
| Semantic review | Asserted invariants, predicates, native operands, owners, types and inherited uses retained |
| Preservation | Original released source, earlier candidates, frozen inputs and prior unsuccessful evidence preserved |

The [candidate report](sysmod-connector-candidate.md) describes changes and controls.
The recorded tool is a clean source build reporting `v0.13.0 Unofficial`; that label is not an
official product release or framework runtime dependency.

## Warning disposition

All [17 occurrences](sysmod-warnings.md) were individually reviewed. None is suppressed, resolved
or waived. Each casts a semantic `Views::View` subject to reflective
`SysML::Systems::ViewUsage`. Native type/reference facts do not prove any concrete value passes
or universally fails that cast. An empty cast/exposure can make a later `forAll` vacuous.

For each viewpoint actually claimed, qualify a real bound subject, nonempty eligible exposure,
forbidden-content refusal, wrong-subject guard and exact included/excluded IDs from native exposes
and inherited filters. No diagram inventory is imposed on unselected optional viewpoints.

The pinned SkyView source records native viewpoints/view conditions as open and exposes calculation
evaluation rather than a qualified native viewpoint execution route. Existing product work remains
in [SkyView #51](https://github.com/Rexus/SkyView/issues/51) and
[#137](https://github.com/Rexus/SkyView/issues/137). Static acceptance does not implement that work [1][2].

## Framework release scope

The [v0.2.0 acceptance record](../releases/v0.2.0.md) owns the standalone public framework scope,
synthetic adoption evidence and release gates. Optional methodology-library execution and external
consumer pilots are separately tracked. Separating them from the release capability does not
convert any incomplete qualification or pilot into a pass.

Original upstream 5.1.8 remains unqualified on the strict toolchains tested in attempts 002–003.
The derived candidate's static pass does not replace that result. No consuming repository, shared
service, toolchain default or historical release is changed by this decision.

## References

1. [Pinned SkyView capability boundary](https://github.com/Rexus/SkyView/blob/408ccca048d581c71ba93156f651f25a9a08e01b/docs/standards.md#L332)
   and [viewer coverage](https://github.com/Rexus/SkyView/blob/408ccca048d581c71ba93156f651f25a9a08e01b/docs/viewer-design.md#L221).
2. [Pinned calculation-only entry](https://github.com/Rexus/SkyView/blob/408ccca048d581c71ba93156f651f25a9a08e01b/internal/standards/SkyViewValidator.java#L158).
3. [Public replay procedure](../../qualification/sysmod-v5/README.md).
