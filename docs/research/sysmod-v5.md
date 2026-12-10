# Optional SYSMOD library intake

Recorded 2026-12-10. SYSMOD v5 informs the method; installing a methodology library is a separate
choice. Neither upstream nor a derived candidate is required to use the [common core](../core.md),
profiles or manual adoption path.

## Pinned public source

The [intake lock](../../libraries/sysmod/lock.json) identifies release 5.1.8 at commit
`34866a076ec17e7afc4607854562b041160b7226`, source hashes, license and excluded material.
The selected native closure is `SYSMOD.sysml`, `MBSEMethodology.sysml` and
`SYSMODMethodology.sysml`. The source commit was recorded as unsigned. File hashes identify
acquired bytes and do not establish native compatibility.

## Recorded attempts

The linked JSON files are **sanitized public summaries with new identities**, not original raw
reports. They retain original-record and diagnostic-report hashes. Original machine-bound records
and raw artifacts were preserved separately; no validation was rerun for this cleanup.

| Attempt | Exact scope and retained outcome |
| --- | --- |
| [001](../../qualification/sysmod-v5/attempt-001.json) | Unchanged closure exceeded five minutes; no completed semantic verdict |
| [002](../../qualification/sysmod-v5/attempt-002.json) | Unchanged closure completed on formal Pilot 0.59.0 / 2026-04: 76 errors, 17 warnings; no timeout recurrence or causal fix claim |
| [003](../../qualification/sysmod-v5/attempt-003.json) | Pilot 0.63.1 and 0.64.0, each with corresponding Beta 2 libraries, reproduced 76 errors and 17 warnings. Toolkit 0.12.0 reported no closure findings but failed mandatory connector negatives |
| [004](../../qualification/sysmod-v5/attempt-004.json) | Connector-only candidate passed direct Pilot with 17 warnings; full SkyView lint failed four supplemental attribute findings |
| [005](../../qualification/sysmod-v5/attempt-005.json) | Connector-plus-assertion candidate passed both implemented static gates: zero errors and the same 17 warnings |

This bounded search did not qualify unchanged 5.1.8 or establish incompatibility with every tool.
Attempt 003's independent aggregate guard failed after an active review note changed. A separate
reconciliation preserved the material-input distinction; the failed aggregate was not relabeled passed.

The upstream errors were 75 `validateConnectorTypeFeaturing` and one
`validateConnectorRelatedFeatures`. Reduced controls reproduced the relevant native rules.
A permissive validator result without mandatory negative controls was not accepted.

## Independent native fixtures

The [base-language fixture](../../qualification/sysmod-v5/NativeContextReference.sysml) is synthetic.
Its retained positive/corrected checks and missing-type refusal establish bounded native ownership,
actor/stakeholder memberships, reference bindings and composition distinctions.

The [methodology fixture](../../qualification/sysmod-v5/MethodologyContextReference.sysml) depends
on the pinned SYSMOD source. It is not a qualified runtime or graphical example. A valid base-language
fixture does not establish a passing full methodology closure.

## Rights and reproducibility

The inspected upstream pin carries Apache-2.0. Selected headers and the exact license were reviewed;
no `NOTICE` file was found at that inspected pin. That observation does not remove obligations from
later versions or independently acquired materials. Books, standards and website material retain
their own terms and are not redistributed here.

[Candidate patches](sysmod-connector-candidate.md) retain their Apache license and modification
notices outside the reusable bundle. The [portable replay path](../../qualification/sysmod-v5/README.md)
records the source, candidate and tool pins without a workstation or private-project dependency.

## References

1. [Upstream source at the acquired pin](https://github.com/MBSE4U/sysmod-sysmlv2/tree/34866a076ec17e7afc4607854562b041160b7226).
2. [Exact upstream license](https://github.com/MBSE4U/sysmod-sysmlv2/blob/34866a076ec17e7afc4607854562b041160b7226/LICENSE).
3. [Independent candidate result and limits](sysmod-v020-qualification.md).
