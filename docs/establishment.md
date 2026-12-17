# Establishment and public-source record

Snapshot 2026-12-16. [CodeOOf/engineering-framework](https://github.com/CodeOOf/engineering-framework)
is public. [v0.4.0 — One system, one connected model](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.4.0)
is the verified latest stable, immutable release. Its source, owner-signed tag, exact hosted checks
and all four anonymous Linux download hashes are verified.

## Contents

- [Published v0.4.0 baseline](#published-v040-baseline)
- [Accepted scope and preservation](#accepted-scope-and-preservation)
- [v0.4.0 backlog closeout](#v040-backlog-closeout)
- [Historical v0.3.0 baseline](#historical-v030-baseline)
- [Historical v0.2.0 closeout snapshot](#historical-v020-closeout-snapshot)
- [Historical v0.1.0 baseline](#historical-v010-baseline)

## Published v0.4.0 baseline

| Item | Verified identity |
| --- | --- |
| Released source | [f48f374b01701aeac73f536c7abb2656ac60f569](https://github.com/CodeOOf/engineering-framework/commit/f48f374b01701aeac73f536c7abb2656ac60f569) |
| Source tree | `79886f9660a27cf97e6bba96b576382a6e855ef8` |
| Integration | Verified signed squash merges of [PR #24](https://github.com/CodeOOf/engineering-framework/pull/24), [PR #25](https://github.com/CodeOOf/engineering-framework/pull/25) and [PR #26](https://github.com/CodeOOf/engineering-framework/pull/26) |
| Signed annotated tag | `v0.4.0`, object `f62a68725a04fad392bb08e12f9132f5a652093b` |
| Main source CI | [Run 49897817347](https://github.com/CodeOOf/engineering-framework/actions/runs/49897817347) |
| Tag-triggered CI | [Run 49911580080](https://github.com/CodeOOf/engineering-framework/actions/runs/49911580080) |
| Publication | Release ID `485504478`, published `2026-12-16T21:46:52Z` |

GitHub signature verification passed for source and tag; native OpenPGP verification passed for
the tag. Source-local verification was unavailable because GitHub's public signing key was missing,
as recorded separately in the publication receipt. Exact main and tag CI passed Linux
foundation consistency, 55 regressions, 19 standalone checks and public preview. Final guidance
builds from accepted source are byte-identical; their 24 payload files and embedded manifest
match the signed Git source. Fresh anonymous Linux downloads of all four assets match prepared
bytes, GitHub digests and GNU checksum verification. The tag annotation also binds SHA256SUMS itself.

The [publication receipt](../release/v0.4.0/publication.json) owns the exact asset identities,
observed release state and hosted closeout. The immutable published `release-evidence.json` is the
original pre-tag build snapshot. This later receipt supplements its pending fields without
rewriting it, the release source, tag or assets.

## Accepted scope and preservation

The [v0.4.0 acceptance record](releases/v0.4.0.md) covers coherent native ownership/reuse,
meaningful transitive root paths, recursive dependency/consumer impact, bounded connectivity
controls and presentation independence. It includes owner-based source organization and lifecycle
V&V guidance with distinct objectives, criteria, traceability and conclusions.

This is a reusable method and bounded static evidence, not general tool qualification, executed
invariants, product behavior, stakeholder validation or formal standards compliance. Consumer
adoption remains separately authorized. Existing layouts and pins are preserved.

[PR #22](https://github.com/CodeOOf/engineering-framework/pull/22) remains an independent open
follow-up. The original signed candidate `09f82c490f8ec62e4ab1d2ed473bfe8ab837e612` remains unchanged.
No consuming project or shared service was changed by publication or this closeout. Testing is
Linux-only; personal agent guidance is independent of the framework.

## v0.4.0 backlog closeout

[EF-017 / #27](https://github.com/CodeOOf/engineering-framework/issues/27) is closed as completed
with native Status `Done`. [Milestone 4 — v0.4.0](https://github.com/CodeOOf/engineering-framework/milestone/4)
closed at `2026-12-16T22:30:47Z`. Its direct inventory contains only #27 and the direct open query
returned zero.

The issue and milestone were created after publication to reconcile the already-versioned
EF-017 release intent. They are explicitly post-release tracking, not evidence that hosted
tracking existed before release. Earlier completed issues and milestones were left unchanged.
The versioned [plan](../roadmap/plan.json) links the actual hosted records; GitHub owns their state.

## Historical v0.3.0 baseline

[v0.3.0](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.3.0) was published
2026-12-12 from `00e8e87bdd2d265d9790e28f9b98ab7fd9d8bdfb`. Its
[acceptance](releases/v0.3.0.md), [bounded compatibility](releases/v0.3.0-compatibility.md) and
[completed release issue #20](https://github.com/CodeOOf/engineering-framework/issues/20)
retain the owner-accepted tool/software/infrastructure scope, limitations and four asset identities.
The earlier #7/#9/#11/#12/#13 outcomes completed that bounded scope; broader product or deployment
claims do not follow. Those historical refs, assets and consumer pins remain unchanged.

## Historical v0.2.0 closeout snapshot

The following records describe the 2026-12-10 v0.2.0 closeout. References to remaining/open pilot
work below describe that historical snapshot; current bounded dispositions are recorded above.

### Published v0.2.0 baseline

| Item | Verified identity |
| --- | --- |
| Released source | [c0bf20167ed53a7404ebe766f9b7385291d583e9](https://github.com/CodeOOf/engineering-framework/commit/c0bf20167ed53a7404ebe766f9b7385291d583e9) |
| Source tree | `64b03b845e4b6127698224d442c657d38a652b73` |
| Integration | [PR #18](https://github.com/CodeOOf/engineering-framework/pull/18), owner-authorized signed squash merge |
| Signed annotated tag | `v0.2.0`, object `036408eb71d89865a25fa1ede4621153e4599f88` |
| Main source CI | [Run 48618001178](https://github.com/CodeOOf/engineering-framework/actions/runs/48618001178) |
| Tag-triggered CI | [Run 48630296266](https://github.com/CodeOOf/engineering-framework/actions/runs/48630296266) |
| Publication | Release ID `477251284`, published `2026-12-10T20:04:12Z` (21:04:12 Europe/Stockholm) |

GitHub and native OpenPGP verification passed for the source and tag. Source verification used
GitHub's published public key in an isolated verification keyring; the existing signer configuration
was unchanged. Both hosted runs passed foundation checks, 32 regressions, 19 standalone adoption
checks and the public-preview checks on the exact released source.

The [publication receipt](../release/v0.2.0/publication.json) owns the observed release state and
downloaded-asset identities. Read-back confirmed public visibility, `draft: false`,
`prerelease: false`, latest release selection and `immutable: true`. All four uploaded digests
and fresh anonymous downloads matched the prepared files. Two final 23-file guidance bundles built
from the released commit were byte-identical.

### Accepted scope and remaining work

The owner accepted the standalone public scope, MIT for original framework content, the identified
historical-disclosure disposition, signed integration and public release publication on 2026-12-10.
The [rights policy](../RIGHTS.md) and retained third-party notices define the distribution boundary.

All [v0.2.0 acceptance gates](releases/v0.2.0.md) are complete for the declared framework scope:
a self-contained method, profiles, native modeling guidance, manual adoption and a synthetic
adoption/update/recovery/rollback rehearsal. Personal skills, private repositories, credentials
and a running modeling service are not framework prerequisites.

Optional [SYSMOD research](research/sysmod-v020-qualification.md) retains its original failures,
separate corrected-source static pass and all 17 unresolved executable-viewpoint warnings.
[Tool qualification #7](https://github.com/CodeOOf/engineering-framework/issues/7) and
[implementation pilots #9](https://github.com/CodeOOf/engineering-framework/issues/9) remain separate
outcomes. Publishing this framework does not qualify every tool construct, execute native viewpoints,
establish formal standards compliance or approve an adoption in another project.

### Evidence and disclosure boundaries

The source [preparation evidence](../release/v0.2.0/evidence.json) and published
`release-evidence.json` are dated preparation snapshots. Their earlier pending-publication fields
were preserved unchanged. The actual [publication receipt](../release/v0.2.0/publication.json)
supplements them; neither this documentation closeout nor the receipt moves the tag or rewrites
the released source or assets.

Before public-source cleanup, tracked and pending files were preserved separately and checked by
hash. Original unsuccessful qualification attempts and raw evidence remain retained. Public summaries
have new identities and original-record/report hashes; nonpublic consumer detail and machine paths
are excluded from the current source and distributions.

The owner accepted the identified existing historical disclosures for public retention. This is a
limited disposition, not historical erasure or complete secret-history clearance. The
[publication review](../distribution/publication.md) continues to govern new source and exports.
Consuming projects and shared services were unchanged by release preparation, publication and this
documentation closeout.

### Backlog closeout

[Milestone 2 — v0.2.0 — Public standalone foundation](https://github.com/CodeOOf/engineering-framework/milestone/2)
closed at `2026-12-10T20:34:44Z`. Its direct issue inventory contains exactly
[#8](https://github.com/CodeOOf/engineering-framework/issues/8),
[#10](https://github.com/CodeOOf/engineering-framework/issues/10),
[#14](https://github.com/CodeOOf/engineering-framework/issues/14) and
[#17](https://github.com/CodeOOf/engineering-framework/issues/17): all are closed as completed,
with native Status `Done`, and the direct open-issue query returned zero. GitHub's aggregate
milestone counters were inconsistent at verification; the direct inventory and issue states
establish this scoped closeout. The [publication receipt](../release/v0.2.0/publication.json)
retains the verified hosted evidence.

[Tool qualification #7](https://github.com/CodeOOf/engineering-framework/issues/7) and
[implementation pilots #9](https://github.com/CodeOOf/engineering-framework/issues/9) remain open in
[future milestone 3](https://github.com/CodeOOf/engineering-framework/milestone/3). Release publication
does not close their unfinished outcomes. Hosted issue state remains authoritative over the
generated roadmap.

## Historical v0.1.0 baseline

The [v0.1.0 acceptance record](releases/v0.1.0.md) records publication on 2026-12-05 under the
then-private distribution policy. Its immutable source and tag identities remain:

| Item | Recorded identity |
| --- | --- |
| Released source | `0418b8405516755d13ee821f2a63c705f3bf665d` |
| Signed annotated tag | `v0.1.0`, object `acbc7f4f735c5ddda14f83896e31e8b041acf031` |
| Main source CI | [Run 47526062597](https://github.com/CodeOOf/engineering-framework/actions/runs/47526062597) |
| Tag-triggered CI | [Run 47529621298](https://github.com/CodeOOf/engineering-framework/actions/runs/47529621298) |
| Publication | [v0.1.0 release](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.1.0), release ID `470383216` |

Historical verification recorded valid signatures, successful exact-source CI and downloaded asset
hashes. These are dated release observations, not a new audit of every hosted setting. Original
v0.1.0 source, tag, asset bytes and historical rights statements are unchanged.
