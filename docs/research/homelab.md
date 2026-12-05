# Homelab practice review

Inspected read-only through the GitHub connector on 2026-12-05. This record summarizes reusable
engineering practices; it contains no copied implementation, operational inputs or deployment design.
Source contents and wiring were inspected. No Homelab checks were rerun, and no consumer was modified.

## Contents

- [Inspected baseline](#inspected-baseline)
- [Practices to retain](#practices-to-retain)
- [Conflicts and gaps](#conflicts-and-gaps)
- [Distribution implications](#distribution-implications)
- [References](#references)

## Inspected baseline

| Item | Verified observation |
| --- | --- |
| Repository | `Rexus/homelab`, public; default branch `main` |
| Default head | `607b1e6b9f008524142ae2001038d0880976424b`; tree contains only `.gitignore` and `LICENSE` |
| Engineering branch | `feat/private-cloud-instance-model` at `f69366a60e9c97d07e34c0b159f9cf1ca28b3915`, committed 2026-11-27 |
| Protection | Both branch-list entries report `protected: false`; detailed rules were not assessed |
| Agent entry point | No `AGENTS.md` in the complete engineering-branch tree; `.ai/context.md` owns assistant context |
| GitHub backlog | Issues and pull request collections both returned empty lists |
| Roadmap | No dedicated roadmap/backlog file found; decision log and hidden qualification records hold planned work |
| Access limits | Connector rejected milestone and Actions workflow-list endpoints; their absence was not established |

The engineering branch is the inspected source of practices, not a confirmed merged or released baseline.
Adoption must preserve that distinction. [1][2]

## Practices to retain

| Practice | Framework consequence |
| --- | --- |
| Git holds accepted model, implementation and verification definitions; graphical edits return as bounded, reviewed source proposals | Keep one accepted baseline and an explicit reconciliation step before model publication [3] |
| Authored native SysML owns intent; generated SVG diagrams and Markdown matrices mirror subsystem ownership | Separate semantic sources, curated views, presentation settings and evidence; preserve stable element identities [4] |
| Requirements, verification intent, executable bindings and observed evidence have different owners | A trace, satisfaction assertion, parser pass or simulation must never become an implementation pass [5] |
| Reports start from every applicable obligation and retain failures and gaps | Show failed, blocked, uncovered, stale, incomplete and missing results alongside passes; waivers remain decisions [5] |
| Evidence fingerprints material inputs and the newest attempt wins | Do not fall back to an older passing attempt after failure, interruption, skip or changed inputs [5] |
| The same verification entry runs locally and in CI; failed artifacts are retained | Share the gate contract across adapters and distinguish a local rehearsal from hosted execution [5][6] |
| Reusable upstream material and private operational work have separate owners | Keep examples, live inputs, credentials, state and project records under explicit disclosure and custody rules [7] |
| Generated distribution records managed hashes and preserves project records | Use explicit managed paths and provenance, report conflicts, support preview and review before updating [8] |
| Decisions record status, rationale, consequences and review triggers | Carry accepted and superseded history; capability names stay independent of selected products [9] |

Project-specific tooling, authority boundaries and product choices remain in Homelab. Its CI uses GitLab;
the common core should not require a hosting migration. Its assistant context also requires a human
signed commit/push handoff. Preserve project-specific release authority when adopting common guidance. [2][6]

## Conflicts and gaps

- Current requirement guidance says the isolated gate remains incomplete because a declared
  source-connection-refusal acceptance variant lacks an executable check. The all-scope gate also
  fails on missing site evidence. These are documented current gaps, not newly executed results. [5]
- The historical 2026-11-20 verification record reports an isolated pass for an earlier scope.
  Preserve its date and scope; it does not override the later acceptance gap. Hosted GitLab execution
  is expressly unverified; the record describes a clean-container rehearsal. [5][10]
- General SysML round-trip editing, arbitrary untraced-code discovery and manual site-evidence
  ingestion are outside the implemented bounded model/verification loop. [3][5]
- The architecture README guardrail table still links to obsolete `views/` paths, and an evidence
  entry retains older source filenames. Reuse process meaning and provenance rather than copying
  stale navigation. No consumer links were repaired in this assignment. [4][11]
- No shared engineering-framework version pin was found. Reviewed shared revisions and generated
  file hashes are useful precedents, but do not yet constitute framework adoption. [8]
- MIT notices attach to copied or substantially derived upstream material. Generated projects choose
  their own terms for independently authored content; automatic project-wide relicensing is unsuitable. [8]

## Distribution implications

A private framework with a reviewed, sanitized vendored subset fits the observed ownership model.
Lock an exact source commit and approved file hashes; require review for local drift or an upstream
update. Keep project extensions outside the managed subset. Public consumers need self-contained
approved files and local CI entry points; their ordinary builds must not require private credentials
or fetch private reusable workflows. This is a proposed framework decision, not existing Homelab behavior.

Minimum acceptance cases for that distribution design:

- Identical input produces identical bytes and no changes on repeat application.
- A changed, missing or unexpected managed file fails verification; unrelated project files remain intact.
- Absolute paths, traversal, duplicate targets and symlinks escaping the allowed root are rejected.
- A wrong source revision or checksum stops an update before replacement; a failed write preserves
  the previous usable baseline and lock.
- Local modifications require an explicit reviewed resolution; changing a lock alone cannot bless drift.
- Only allowlisted material enters the package. Research records, private links, source metadata,
  secrets and unrelated repository files are excluded unless separately approved for disclosure.
- A public synthetic consumer validates without private repository access; notices survive distribution.
- Upgrade and rollback compare reviewed baselines without overwriting project-owned requirements,
  architecture, backlog, agent extensions or operational records.

These are recommended acceptance tests; no distribution implementation was tested in this review.

## References

All repository source links below use the exact inspected commit. Accessed 2026-12-05.

1. [Default branch](https://github.com/Rexus/homelab/tree/607b1e6b9f008524142ae2001038d0880976424b) and [engineering commit](https://github.com/Rexus/homelab/commit/f69366a60e9c97d07e34c0b159f9cf1ca28b3915).
2. [Assistant context](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/.ai/context.md).
3. [Model development workflow](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/model-change-workflow.md).
4. [Architecture entry point](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/architecture/README.md).
5. [Requirement results and CI](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/requirement-reporting.md).
6. [CI entry point](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/scripts/architecture/architecture_ci.py) and [pipeline](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/.gitlab-ci.yml).
7. [Repository workflow](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/repository-workflow.md).
8. [Generated repository ownership, refresh and licensing](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/04-development/generated-repositories.md).
9. [Decision log](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/07-decisions/README.md).
10. [Historical requirement verification](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/docs/01-architecture/07-software-intake/requirement-reporting-verification.md).
11. [Evidence entry point](https://github.com/Rexus/homelab/blob/f69366a60e9c97d07e34c0b159f9cf1ca28b3915/artifacts/architecture/evidence/software-intake/README.md).
