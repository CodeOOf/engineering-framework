# Establishment record

Snapshot: 2026-12-05. This record reports observed state, separate from release acceptance criteria.

## Local changes

- Initialized this previously empty workspace as a Git repository on `main`.
- Set intended origin to `https://github.com/CodeOOf/engineering-framework.git`.
- Preserved effective signed commits/tags from the user's existing Git configuration.
- Prepared the common core, three profiles, templates, governance, rights/security, standards review,
  source practice reports, versioned roadmap seed, candidate bundler and foundation CI workflow.
- No commits, tags, pushes, releases or consumer changes have been performed.

## Hosted state and blockers

| Item | Actual result |
| --- | --- |
| Target repository | [CodeOOf/engineering-framework](https://github.com/CodeOOf/engineering-framework) created; repository settings explicitly confirm private visibility |
| Repository creation | Completed through the signed-in built-in browser; no generated initial commit, README or license was added remotely |
| GitHub browser session | User completed sign-in; repository and backlog setup verified in that session |
| Source publication | Not performed; signed commit/push policy retains the human handoff unless explicitly waived |
| Issues/capabilities/milestones | [13 open issues](https://github.com/CodeOOf/engineering-framework/issues), six capability labels and [three open milestones](https://github.com/CodeOOf/engineering-framework/milestones) created and read back; milestone issue counts are 6 / 3 / 4 |
| Native Status/Projects | All 13 issues created in native Backlog; open status selector exposes Backlog, Todo, In progress and In review. Framework Ready maps to Todo; no Project fallback or lifecycle labels needed |
| Main/release rules | [Rulesets](https://github.com/CodeOOf/engineering-framework/settings/rules) page has no rules and says enforcement on this private repository requires GitHub Team. Proposed controls are not enforced; manual signed review/handoff remains the operating procedure |
| Hosted foundation CI | Workflow prepared locally; no target hosted run exists |
| Release | `0.1.0-dev`, untagged and unreleased; all hosted/owner acceptance remains open |

The connector supports issue/file mutations but not repository, milestone or Projects creation. It
still returned 404 for the newly created target, so repository/backlog verification used the signed-in
built-in browser. No app access expansion, alternate personal browser, duplicate authentication setup
or unsigned web/connector commit was used.
Consumer milestone collection reads were rejected by connector endpoint restrictions; issue metadata
provided only partial milestone evidence. These are access limits, not evidence that milestones are absent.

Each issue retains its stable EF work ID, acceptance criteria, capability, milestone and prerequisite
issue links. The [versioned plan](../roadmap/plan.json) now references actual issue/milestone URLs;
its generated table shows planned release intent. Hosted issues own subsequent acceptance/discussion.
Existing consumer work is linked from [qualification issue #7](https://github.com/CodeOOf/engineering-framework/issues/7).
The current setup and enforcement limit are recorded in [governance issue #2](https://github.com/CodeOOf/engineering-framework/issues/2).
No issue was closed or represented as accepted; closed-status transitions were not exercised.

## Verification

Executed in AlmaLinux-10 with Python 3.12.11:

- `python3 tools/check.py`: passed local Markdown links/anchors, README reachability, JSON/version,
  roadmap graph/references and allowlist checks (29 Markdown files, 13 work items, 16 export files).
- Four negative controls on disposable copies correctly rejected a broken local link, unknown roadmap
  dependency, dependency cycle and stale generated roadmap. The same foundation entry checks the table.
- `python3 -B -m unittest discover -s tests -p test_bundle.py -v`: all nine tests passed. Synthetic
  fixtures proved deterministic archives, payload hashes, changed-input detection and refusal of unsafe
  paths/private research, invalid pins, symlinks, duplicate entries, missing inputs and overwrites.
- Private bundle selection review: all 16 files present and all 23 local links resolve within the selection.
- Existing signing settings verified enabled for commits and tags; exact intended origin verified.

The deterministic tests use synthetic fixtures. No actual release archive with an invented source SHA
was produced: that awaits a signed source baseline. No hosted target workflow has run. Consumer tests
and the local SkyView server were not exercised. Research is inspection evidence only.

## Signed source handoff

The complete accumulated foundation is prepared as one initial signed commit on local `main`, with
origin `https://github.com/CodeOOf/engineering-framework.git`. Commit/tag signing remains enabled using
the existing user configuration. The user runs the supplied signed commit and initial push commands;
no agent commit or push is performed.

After publication, verify the remote source SHA and hosted foundation checks and retain their evidence.
Proposed server-enforced main/release protections remain an open governance decision under the current
plan limit. Owner acceptance and all v0.1.0 criteria precede a release. Consumer adoption and public
disclosure remain separately authorized work.
