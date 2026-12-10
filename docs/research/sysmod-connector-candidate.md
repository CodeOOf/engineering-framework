# Separate SYSMOD source candidates

Recorded 2026-12-10. These derivatives are source-level research, not official upstream releases
or an adopted methodology library. The original 5.1.8 and previous attempts remain distinct.
Public records are sanitized summaries; original raw evidence was retained separately.

## Connector candidate

`sysmod-5.1.8-codeoof-connector-001` derives from upstream commit
`34866a076ec17e7afc4607854562b041160b7226`. The
[manifest](../../qualification/sysmod-v5/candidates/connector-001/manifest.json) identifies its
[exact patch](../../qualification/sysmod-v5/candidates/connector-001/connector-fix.patch), source
hashes, Apache license and [attempt-004 result](../../qualification/sysmod-v5/attempt-004.json).

The patch adds 21 derived referential action usages with fixed value bindings to existing composite
actions, then changes the initial action feature of 75 rejected connector endpoints. It retains
action composition, owner scope, chain suffixes, roles and association definitions. The alias denotes
the same values but is a distinct model feature, which matters for projection.

Two explicit tool/product end references retain the connection specialization and inherited per-tool
crossed feature. Native graph inspection confirmed the declared end relationships. Both paired and
crossed two-tool instances passed the static checker; this is not executed instance-value enforcement.
A correct cross root passed and a wrong root was refused by the native cross-subsetting rule.

Direct Pilot passed the closure with 17 warnings. Full SkyView lint failed four supplemental attribute
findings. That mandatory failure remains the candidate's outcome.

## Attribute follow-up

`sysmod-5.1.8-codeoof-native-002` adds `ref` before the existing assertions in
`Assessment::scoreRange` and `Percentage`, plus modification notices.
The [manifest](../../qualification/sysmod-v5/candidates/native-002/manifest.json) identifies the
[cumulative patch](../../qualification/sysmod-v5/candidates/native-002/cumulative-fix.patch) from
upstream and [incremental patch](../../qualification/sysmod-v5/candidates/native-002/attribute-fix.patch)
from the connector candidate. Both patches replayed byte-for-byte before the recorded checks.

The [attempt-005 summary](../../qualification/sysmod-v5/attempt-005.json) retains exact source, tool
and report identities: direct Pilot and full SkyView lint both passed with zero errors and 17 visible
warnings. Each raw report matched the independently produced application-side report.

## Semantic evidence and limits

Both corrected assertions remain non-negated asserted invariants. Reviewed native graphs retain the
same predicates, operands, contexts, ownership, types and inherited uses. An ordinary unasserted
referential constraint also passes lint but fails the separate assertion-preservation guard.
A green lint result alone would not have established the preserved obligation.

Reduced explicit-input evaluation gave false/true/true/true/false at -0.01, 0, 0.37, 1 and 1.01.
The Percentage evaluator supplied its resolved `that` referent explicitly. Full runtime binding
and automatic invariant enforcement were not demonstrated.

All [17 cast warnings](sysmod-warnings.md) remain unresolved for executable viewpoint claims.
Native view/expose/filter behavior, API exchange, graphical fidelity and full methodology conformance
are not qualified by the static pass.

## Publication boundary

The patches change only connector bindings, referential assertions and leading modification notices.
They contain no consumer implementation or AI prompt blocks. The exact upstream Apache license
remains beside each candidate; applicable source notices must survive reconstructed source copies.
The framework's MIT license does not relicense these third-party derivatives.

These research artifacts are excluded from reusable distribution selections. Releasing framework
guidance does not install, approve or update either methodology candidate in another project.
