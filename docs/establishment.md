# Establishment record

Snapshot: 2026-12-05. The private [v0.1.0 release](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.1.0)
is published. Its signed source/tag, tag-triggered CI and all four downloaded asset hashes are verified.
The six foundation issues and release milestone are closed. Consumer adoption and tool qualification
remain later work; no standards compliance or public redistribution is implied.

## Contents

- [Published baseline](#published-baseline)
- [Hosted CI verification](#hosted-ci-verification)
- [Published distribution](#published-distribution)
- [Backlog and governance](#backlog-and-governance)
- [Release acceptance](#release-acceptance)
- [Retained evidence and history](#retained-evidence-and-history)
- [Next adoption work](#next-adoption-work)

## Published baseline

- Checkout: `C:/Users/vhaka/source/engineering-framework`; `main` tracks `origin/main` at
  `https://github.com/CodeOOf/engineering-framework.git`.
- GitHub metadata confirms private visibility and default branch `main`.
- Released source: [0418b8405516755d13ee821f2a63c705f3bf665d](https://github.com/CodeOOf/engineering-framework/commit/0418b8405516755d13ee821f2a63c705f3bf665d),
  `chore(release): prepare v0.1.0`; `VERSION` is `0.1.0` with a matching changelog entry.
- Local HEAD, tracking ref and live remote `main` agreed on that full SHA at release verification.
- Both local commit verification and GitHub's commit API report a valid signature. GitHub recorded
  verification at `2026-12-05T13:38:02Z`.
- Annotated signed tag `v0.1.0`: object `acbc7f4f735c5ddda14f83896e31e8b041acf031`, peeled commit
  `0418b8405516755d13ee821f2a63c705f3bf665d`. Local `git verify-tag --raw` returned `GOODSIG`/`VALIDSIG`;
  GitHub independently reports `verified: true`, reason `valid`, at `2026-12-05T14:18:27Z`.
- Commit/tag signer fingerprint: `06F3E2572518F16E23481927AFC7CBB63E06B5AA`, matching the existing key.
  Local key trust is separate from the cryptographic result.
- The user signed and pushed the source commit and tag. The agent published the release after the
  explicitly authorized verification. This closeout changes documentation after the release; it does
  not alter the signed source, tag or published artifacts.

## Hosted CI verification

Both runs identify the exact released source above, attempt 1, push event and successful completion:

| Run | Ref | Evidence |
| --- | --- | --- |
| [47526062597](https://github.com/CodeOOf/engineering-framework/actions/runs/47526062597) | `main` | Foundation check and all 13 bundle/version tests passed |
| [47529621298](https://github.com/CodeOOf/engineering-framework/actions/runs/47529621298) | `v0.1.0` | Independent tag-triggered foundation check and all 13 tests passed |

Tag job `foundation` (`145703668831`) completed every returned step successfully. Its actual logs report
29 Markdown files, 103 local links, 2 JSON files, 13 work items and 16 export files; `Ran 13 tests`, `OK`.
The exact-source local Linux check also passed. Logs and receipts are retained below; hosted log access
follows GitHub retention. No separate durable test-report artifact is uploaded by this workflow.

Retained negative controls reject broken links, unknown dependencies, dependency cycles and stale
roadmaps. Bundle/version tests cover unsafe paths, symlinks, invalid pins, duplicate/missing inputs,
changed payloads, overwrite refusal and version/changelog/tag mismatch. These are foundation checks;
consumer tests, native SysML semantics and the local SkyView server were not exercised for this release.

## Published distribution

GitHub release ID `470383216` was published at `2026-12-05T14:23:42Z` (15:23:42 Europe/Stockholm).
Read-back confirms `draft: false`, `prerelease: false`, tag `v0.1.0` and private repository visibility.
All four prepared assets were uploaded, downloaded again and checked against both local SHA-256 values
and GitHub digests. The [release](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.1.0)
provides these exact assets:

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| `codeoof-engineering-framework-v0.1.0.tar` | 51200 | `549bdd0dd4b37b42dea6f54af86ca35f495fdb691c5d275a9ccabb43e8a3b3af` |
| `manifest.json` | 2751 | `2b37ea5af8b9d7d322a2b442d82cc545c3a940b12185a3f67d350591563c4522` |
| `release-evidence.json` | 1871 | `86e2f81a4dd7287d89d28ead7b154c7274e8abe98ea51c452e1ea50b7f6c0033` |
| `SHA256SUMS` | 275 | `d6c6d159c6d7c5bb9c65d5eaacf9980b93f232893ded49ff24982f387f127ee1` |

Two exports from `git archive` of the signed source are byte-identical. The archive has exactly
17 normalized regular members: manifest plus the 16 allowlisted payloads. Every payload matches its
source blob, length and hash; all 23 selected-file local links resolve. Manifest source/version match
the signed release, with private visibility and `public_redistribution_grant: false`.

The published `release-evidence.json` is intentionally the original pre-tag snapshot. Later actual-tag,
CI and publication receipts supplement it; none of the four published assets was rewritten after tagging.
GitHub reports `immutable: false`. Preservation is the accepted manual control, not server enforcement.

## Backlog and governance

Closeout read-back at `2026-12-05T16:11:21Z` confirms:

| Milestone | Actual issue state | Milestone state |
| --- | --- | --- |
| [v0.1.0](https://github.com/CodeOOf/engineering-framework/milestone/1) | [#1](https://github.com/CodeOOf/engineering-framework/issues/1)–[#6](https://github.com/CodeOOf/engineering-framework/issues/6) closed as completed; native Status `Done` | Closed |
| [v0.2.0](https://github.com/CodeOOf/engineering-framework/milestone/2) | #7–#9 remain open, native `Backlog` | Open |
| [v0.3.0](https://github.com/CodeOOf/engineering-framework/milestone/3) | #10–#13 remain open, native `Backlog` | Open |

Every completed issue now has checked criteria and source-pinned release evidence. Remaining issues
reference the published baseline without claiming their own criteria passed. SkyView adoption
[#11](https://github.com/CodeOOf/engineering-framework/issues/11) carries the concrete next-step outline.
All six capability labels and 13 unique issue URLs remain present. Native Ready maps to Todo; no Project
fallback or lifecycle labels are needed. The [versioned plan](../roadmap/plan.json) retains release intent
and dependencies; its original bootstrap acceptance bodies remain frozen rather than becoming a second
status database.

The milestone API rollup still returned 6 open / 0 closed for v0.1.0 at closeout, despite individual
read-back showing all six member issues closed/completed/Done. The receipt preserves this discrepancy;
individual issue state and the independently read-back closed milestone establish the closeout.

The GitHub connector can now read this repository and updated the issues. It does not expose milestone
management; the milestone was closed through the API using the existing Git sign-in, without saving or
exposing credentials. No consumer files, issues or permissions were changed.

The earlier [rulesets inspection](https://github.com/CodeOOf/engineering-framework/settings/rules)
reported that enforcement on this private repository requires GitHub Team; the rulesets API returned
403. No active enforcement is claimed. The owner accepted manual signed review/check/tag controls for
v0.1.0. Review before the next minor release, more contributors or automated signing, or material changes
to method, selected files, rights, recipients or control needs. Closing governance issue #2 accepts that
bounded fallback; it does not claim that server protection or an unattended signer was installed.

## Release acceptance

The owner accepted the method, private CodeOOf distribution and manual controls on 2026-12-05.
The [acceptance record](releases/v0.1.0.md#owner-acceptance) and [RIGHTS.md](../RIGHTS.md) retain the exact
scope: original allowlisted material in private CodeOOf-owned projects. Public redistribution and
unrelated employer/client use remain separate decisions.

| Criterion | Completed v0.1.0 evidence |
| --- | --- |
| A01 | Four dated read-only source reviews with exact refs, conflict register and inspection limits |
| A02 | Owner acceptance of core, three profiles, first-use paths and bounded tailoring |
| A03 | Primary standards/source register and topic-level limits; no compliance claim |
| A04 | Exact-source local Linux and hosted source/tag CI passes; negative controls retained |
| A05 | Two identical exports, safe 16-file selection, full source pin and verified published hashes |
| A06 | Reviewed lock/manifest and manual adoption/update/rollback contract; no updater claimed |
| A07 | Private repository, signed source/tag and remote read-back verified |
| A08 | 13 issues, six capability labels, three milestones and native lifecycle read-back; six completed issues closed |
| A09 | Plan limit recorded and manual controls explicitly accepted with review triggers |
| A10 | Private rights/selection accepted; actual signed tag, manifest/checksums and private publication receipt verified |

The [three release gates](releases/v0.1.0.md#release-gates) are complete for this release. Later tool
qualification, consumer pilots, automated updates and public distribution do not reopen private v0.1.0.

## Retained evidence and history

Final local evidence is in ignored `artifacts/releases/v0.1.0/0418b840/`:
`source-and-ci.json`, `local-check.log`, `bundle-verification.json`, `tag-and-ci-receipt.json`,
`publication-receipt.json`, `backlog-closeout.json`, source/reproducibility archives and downloaded copies.
The publication receipt status is `published_private_verified`; it binds source, signer, tag, hosted run
and local/server/downloaded asset hashes. Final receipts live outside their own source commit to avoid
self-referential hashes. This record supplies durable identities and hashes without changing the release.

Historical foundation `842b88a6b1c148aa80999d187753bdeee39e9713` and its successful
[run 47521256358](https://github.com/CodeOOf/engineering-framework/actions/runs/47521256358) remain separate
from the release evidence. Earlier `v0.1.0-dev` rehearsals are retained under
`artifacts/release-readiness/842b88a/`; preparation logs/input hashes are under
`artifacts/release-readiness/v0.1.0-preparation/`. They are not relabeled final artifacts.
The released source retains the original preparation-era establishment snapshot for historical context.

## Next adoption work

Follow the [SkyView adoption sequence](roadmap.md#skyview-adoption-next-steps). Its public rights decision,
tool qualification, synthetic upgrade/rollback proof and consumer PR remain open. No consuming repository
was modified by establishment or release closeout. This documentation closeout follows the normal signed
human workflow; it does not create another release.
