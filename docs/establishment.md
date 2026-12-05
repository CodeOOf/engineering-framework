# Establishment record

Snapshot: 2026-12-05. Observed evidence is separate from the [release criteria](releases/v0.1.0.md).
The signed foundation is published and its hosted checks pass. The owner has accepted the v0.1.0
method, private CodeOOf distribution and manual controls. Release metadata is prepared; publication
still awaits the signed release commit and the [release gates](releases/v0.1.0.md#release-gates).

## Contents

- [Published baseline](#published-baseline)
- [Signed commit verification](#signed-commit-verification)
- [Hosted CI verification](#hosted-ci-verification)
- [Distribution rehearsal](#distribution-rehearsal)
- [Backlog and governance](#backlog-and-governance)
- [Owner acceptance and preparation](#owner-acceptance-and-preparation)
- [Release readiness](#release-readiness)
- [Current local change](#current-local-change)

## Published baseline

- Working checkout moved to `C:/Users/vhaka/source/engineering-framework`; branch `main` tracks `origin/main`.
- Origin remains `https://github.com/CodeOOf/engineering-framework.git`.
- GitHub repository metadata confirms `private: true` and default branch `main`.
- Local HEAD, tracking ref and a live `git ls-remote` read agree on
  `842b88a6b1c148aa80999d187753bdeee39e9713`.
- The user committed and pushed the initial 41-file foundation. The agent did not commit or push.
- The published foundation contains `VERSION` = `0.1.0-dev`. The prepared working tree now contains
  `0.1.0` and its changelog entry. No tag or release was created by this preparation.

## Signed commit verification

[Foundation commit](https://github.com/CodeOOf/engineering-framework/commit/842b88a6b1c148aa80999d187753bdeee39e9713):
`feat: establish CodeOOf engineering framework foundation`.

- `git verify-commit --raw 842b88a6b1c148aa80999d187753bdeee39e9713` succeeded with `GOODSIG` and `VALIDSIG`.
- Signing fingerprint: `06F3E2572518F16E23481927AFC7CBB63E06B5AA`, matching the existing signing key.
- Git's signature status is `G`; the local key trust result is ultimate. Trust is local configuration,
  separate from the cryptographic signature result.
- GitHub's commit API independently reports `verified: true`, reason `valid`, verified at
  `2026-12-05T12:44:24Z` (13:44:24 Europe/Stockholm).

The GitHub connector still returns 404 for this private repository, and the built-in browser session
was signed out. Read-only API verification therefore used the existing Git authentication without
saving or exposing credentials, broadening app access or operating a personal browser.

## Hosted CI verification

[Foundation run #1](https://github.com/CodeOOf/engineering-framework/actions/runs/47521256358),
run ID `47521256358`, attempt 1, is the sole run returned for this exact foundation SHA.
The push-triggered run is completed with conclusion `success`.

[Job `foundation`](https://github.com/CodeOOf/engineering-framework/actions/runs/47521256358/job/145677916221),
ID `145677916221`, ran on `ubuntu-24.04`, from `12:44:31Z` to `12:44:36Z` on 2026-12-05.
Every returned step completed successfully, including checkout, both verification steps and cleanup.

| Hosted step | Actual log evidence |
| --- | --- |
| Verify foundation | `python3 tools/check.py`: 29 Markdown files, 80 local links, 2 JSON files, 13 work items, 16 export files; passed |
| Verify candidate bundle behavior | `python3 -m unittest discover -s tests -p 'test_*.py'`: ran 9 tests, `OK` |

These are hosted results for the signed foundation commit, not a local rehearsal or evidence for a
later uncommitted edit. Logs were read through the job log endpoint; their continued availability
follows GitHub retention. The workflow does not upload a separate durable test-report artifact.

Earlier local evidence remains applicable to the unchanged tooling: four negative fixture controls
rejected a broken link, unknown dependency, dependency cycle and stale roadmap; bundle safety tests
covered changed inputs, unsafe paths/private research, invalid pins, symlinks, duplicate entries,
missing inputs and overwrites. Consumer tests and the local SkyView server were not exercised.

## Distribution rehearsal

Two local private development bundles were built in AlmaLinux from `git archive` of the exact signed
foundation commit, before editing this record. No working-tree edits entered that source snapshot.
Both identify the real full commit and `v0.1.0-dev`; they are not final release or owner-approved artifacts.

- Exports are byte-identical; all 16 allowlisted payloads match the committed source snapshot, recorded
  lengths and SHA-256 values. Archive membership is exactly the manifest plus the selected files.
- Manifest confirms private visibility and `public_redistribution_grant: false`.
- Candidate archive SHA-256:
  `c74869659e97a1c2d4512b31d00e342495648cab96858c9f93da40953470c68f`.
- Manifest SHA-256:
  `fe4f3d8e9171393fa18347ccd4b2cc0a28bf2d930bca7fd703bc5d0969839141`.
- Source archive SHA-256:
  `a91958ae7b94e3db27775caa1d150cd8e58dac736be9659bf2411f45f2659f0d`.

Local evidence is retained under the ignored directory `artifacts/release-readiness/842b88a/`:
`source.tar`, `guidance-1.tar`, `guidance-2.tar`, `manifest.json` and `verification.json`.
These local artifacts are not uploaded or part of the repository's published files. The hashes above
preserve the observed result in this record; the final accepted release commit must be exported again.
The earlier bundle navigation review found all 23 local links resolve within the 16-file selection.

## Backlog and governance

The API rechecked 13 open issues, all six capability labels and three open milestones, with no issues
closed. [Milestone v0.1.0](https://github.com/CodeOOf/engineering-framework/milestone/1) has 6 open issues;
[v0.2.0](https://github.com/CodeOOf/engineering-framework/milestone/2) has 3;
[v0.3.0](https://github.com/CodeOOf/engineering-framework/milestone/3) has 4.
The [versioned plan](../roadmap/plan.json) holds actual issue/milestone links and release dependencies;
hosted issues own subsequent acceptance and discussion.

Bootstrap read-back verified native Backlog on every issue and open choices Backlog, Todo, In progress
and In review. Framework Ready maps to Todo. No Project fallback or lifecycle labels were needed;
closed-status transitions were not exercised. This check reconfirmed issue state/counts, not every
native Status value. No issues, statuses or consuming repositories were changed during this verification.

The earlier [rulesets UI inspection](https://github.com/CodeOOf/engineering-framework/settings/rules)
showed no rules and stated that enforcement on this private repository requires GitHub Team. The
current rulesets API read returns 403, so active enforcement is not claimed. Manual signed review and
handoff remains the documented operating procedure; the owner explicitly accepted that fallback
for v0.1.0 on 2026-12-05. The limitation is tracked in [governance issue #2](https://github.com/CodeOOf/engineering-framework/issues/2).
Existing product qualification work remains linked from [issue #7](https://github.com/CodeOOf/engineering-framework/issues/7).

## Owner acceptance and preparation

The owner explicitly accepted the engineering method, private CodeOOf distribution and manual controls
for v0.1.0 on 2026-12-05. The authoritative [acceptance record](releases/v0.1.0.md#owner-acceptance)
scopes this to the reviewed method/profiles and unchanged 16-file selection. `RIGHTS.md` now carries
that private-use permission into the package, changing its payload bytes while preserving the 16-path
selection. The old foundation bundle hashes cannot attest these new bytes. Public and unrelated
employer/client use remain separate. Acceptance is not requested again for this scope; material changes or the next minor release trigger review.

Prepared changes set `VERSION` to `0.1.0`, write its changelog entry, separate pre-tag and publication
checks, and add read-only version/changelog/tag consistency to the same local/CI entry point. The
[SkyView assessment](releases/v0.1.0.md#skyview-automation-fit) records the source-pinned precedent and
why unattended signing credentials and the bot writer remain a future option under current manual controls.

Prepared-tree verification in AlmaLinux on 2026-12-05 passed `python3 tools/check.py` and all 13
bundle/version tests. New controls rejected a different explicit tag, a mismatched GitHub tag ref and a
missing current-version changelog entry. The matching version/changelog/tag case also passed.
The final documentation check after recording these results passed as well.

Local logs, the 24 material input hashes and a scope-labeled result are retained under the ignored
`artifacts/release-readiness/v0.1.0-preparation/` directory (`foundation.log`, `tests.log`, `inputs.json`,
`verification.json`). The input digest covers version/changelog/check/export tooling and selected
payloads; it excludes this evolving acceptance/evidence narrative. Its SHA-256 is
`039c77c6a15a7d8832cc18f0aa0314fd5c97a856c7529056ac325c773b7cf798`.
The result explicitly has `source_commit: null`; it is local prepared-tree evidence, not hosted CI.

The existing foundation run and development bundle hashes above remain historical; they are not passing
release evidence for these changed inputs. No future source SHA or final package hash is invented.

## Release readiness

| Criterion | Current evidence and remaining action |
| --- | --- |
| A01 | Dated immutable research and conflict register retained; consuming repositories stayed read-only |
| A02 | Owner accepted the method, profiles and scope on 2026-12-05 |
| A03 | Primary standards/source register and tailoring limits retained; no compliance claim |
| A04 | Foundation hosted CI passed historically; prepared-tree local result below, then exact signed release-commit hosted checks pending |
| A05 | Safety/reproducibility proof retained; current selected content and rights are accepted; final exports/hash review must use the new signed release commit |
| A06 | Pinned manual adoption/update/rollback contract accepted; installer and consumer pilots remain outside this release |
| A07 | Private repository and signed foundation verified; exact new release commit and remote read-back follow the handoff |
| A08 | 13 issues, six capability labels, three milestones and native lifecycle read-back retained; no issues are automatically closed |
| A09 | Owner accepted manual controls for v0.1.0 under the recorded plan limit; review triggers are explicit |
| A10 | Private rights, selection and manual release configuration accepted; actual new signed tag, manifest/checksums and private publication receipt pending |

Remaining sequence is authoritative in [release gates](releases/v0.1.0.md#release-gates): sign/push the
prepared source, require successful CI and deterministic exports at that exact commit, verify the actual
signed tag before publication, and verify private publication afterward. The circular pre-tag wording is
fixed. Later project/tool pilots, automatic updates and public distribution do not block private v0.1.0.

## Current local change

The handoff includes the accumulated establishment-record update from the previous verification and this
release preparation. It changes no consuming repository, signing setup or GitHub integration permissions.
The new commit SHA will exist only after the user signs the staged changes. No agent commit, push, tag
or release publication was performed. Final CI/tag/artifact receipts must be retained outside their own
source commit, with the exact source SHA and checksums, rather than trying to embed a commit's hash in itself.
