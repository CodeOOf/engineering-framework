# Nordverk and Eron practice review

Read-only GitHub connector inspection on 2026-12-05. This record extracts engineering practices;
product designs, code, assets and operational inputs are retained by their owning repositories.

## Contents

- [Observed baselines](#observed-baselines)
- [Practices to consolidate](#practices-to-consolidate)
- [Differences and gaps](#differences-and-gaps)
- [Adoption implications](#adoption-implications)
- [References](#references)

## Observed baselines

| Repository | Default and listed branches | Observed hosted state |
| --- | --- | --- |
| Private `CodeOOf/nordverk` | Only `main`: `dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7` | 13 open issues; no pull requests or releases; listed issues have no assigned milestone. |
| Private `Rexus/eron` | Only `main`: `d7386eba446f05787441fb291aada0affd8a99a8` | No issues, pull requests or releases. No `AGENTS.md` or `.sysml` in the complete recursive tree. |

Branch collections were read with `per_page=100`; each returned one branch. Repository contents,
recursive trees, selected guides, issue bodies and collection metadata supplied the evidence.
No consumer files, issues, settings or local workbenches were changed by this review.

## Practices to consolidate

| Practice | Evidence and application |
| --- | --- |
| Scenario-led increments | Nordverk defines a small scenario, necessary guardrails, alternatives and observable acceptance before realization [1, 2]. Eron sequences implementation through explicit exit gates [6]. |
| One semantic owner | Nordverk keeps native model meaning, derived views, tooling and observed evidence distinct; stable IDs connect consumers [1, 2]. Eron has canonical diagram sources and typed contracts with derived presentation [5, 7]. |
| Honest verification | Both distinguish design/document consistency from running-system evidence [3, 8]. Nordverk requires newest mandatory evidence and preserves unsuccessful attempts [1, 3]. |
| Durable decisions | Both retain decision status, rationale, consequences and review triggers [4, 9]. |
| Commercial intake | Nordverk assesses exact artifact/version, intended use, transitive terms, generated material, commercial restrictions and notices [10]. |
| Backlog ownership | Nordverk assigns specifications to the model, work to Issues, rationale to decisions and optional aggregation to Projects [11]. |

## Differences and gaps

- Nordverk's dated README, decisions, backlog and verification prose still describes repository/issue
  creation as pending. The inspected GitHub repository and 13 existing issues supersede that status
  narrative; the consumer documentation was left unchanged.
- Nordverk uses `now`, `next` and `later` labels. These do not establish native Project Status fields.
  Project membership, Status fields and board configuration were not verified.
- Nordverk already tracks live tool qualification [12], faithful native requirement reports [13],
  a portable CI gate [14] and a bounded generation experiment [15]. Framework work should link those
  consumer-owned gaps instead of duplicating their implementation backlog.
- Eron's established Mermaid/schema workflow has no native SysML baseline. Keep its useful sources;
  adopt semantic modeling only for an agreed slice with demonstrable value.
- Eron's documentation workflow automatically commits generated output to `main` [16]. Treat that
  as an explicit project-specific policy, with its signing/review implications, rather than a common default.
- The connector rejected milestone collection URLs as outside its allowed endpoint set. Actual
  milestone inventories remain unverified; empty issue milestone assignments do not prove none exist.
- No models were executed, checks rerun, hosted runs assessed, hardware exercised or runtime claims
  independently reproduced. Source inspection establishes recorded practice and intended checks only.

## Adoption implications

Use Nordverk as the first systems-profile pilot: reconcile its current issue-backed planning state,
pin the framework baseline and apply one existing scenario through its established gate. Coordinate
tool qualifications with SkyView. Adopt Eron later through core/software governance, a first hosted
work slice and its existing contract checks; preserve diagram ownership and record runtime gaps.

## References

1. [Nordverk agent instructions](https://github.com/CodeOOf/nordverk/blob/dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7/AGENTS.md).
2. [Nordverk engineering method](https://github.com/CodeOOf/nordverk/blob/dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7/docs/engineering.md).
3. [Nordverk verification record](https://github.com/CodeOOf/nordverk/blob/dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7/docs/verification.md).
4. [Nordverk decisions](https://github.com/CodeOOf/nordverk/blob/dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7/docs/decisions.md).
5. [Eron repository front door](https://github.com/Rexus/eron/blob/d7386eba446f05787441fb291aada0affd8a99a8/README.md).
6. [Eron implementation sequence, section 10](https://github.com/Rexus/eron/blob/d7386eba446f05787441fb291aada0affd8a99a8/ERON-implementation-guide.md#10-implementation-sequence).
7. [Eron contract ownership](https://github.com/Rexus/eron/blob/d7386eba446f05787441fb291aada0affd8a99a8/contracts/README.md).
8. [Eron validation and acceptance](https://github.com/Rexus/eron/blob/d7386eba446f05787441fb291aada0affd8a99a8/docs/validation.md).
9. [Eron decision record](https://github.com/Rexus/eron/blob/d7386eba446f05787441fb291aada0affd8a99a8/docs/decisions/0001-independent-lifetimes.md).
10. [Nordverk commercial intake policy](https://github.com/CodeOOf/nordverk/blob/dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7/OSS_POLICY.md).
11. [Nordverk backlog ownership](https://github.com/CodeOOf/nordverk/blob/dd682bbd1221b7d96d09f1d14ceff4a6c8d733c7/docs/backlog.md).
12. [Nordverk live tool qualification issue](https://github.com/CodeOOf/nordverk/issues/9).
13. [Nordverk native reporting issue](https://github.com/CodeOOf/nordverk/issues/10).
14. [Nordverk CI adapter issue](https://github.com/CodeOOf/nordverk/issues/11).
15. [Nordverk bounded generation issue](https://github.com/CodeOOf/nordverk/issues/12).
16. [Eron documentation workflow](https://github.com/Rexus/eron/blob/d7386eba446f05787441fb291aada0affd8a99a8/.github/workflows/documentation.yml).
