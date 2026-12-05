# Practice consolidation

Read-only inspection on 2026-12-05 used the GitHub connector, including branches, complete relevant
trees, guidance, issues, roadmap records and available release/CI/ruleset metadata. No consumer files
were changed and no consumer tests were rerun. Immutable source references are in the reports.

| Report | Baseline distinction |
| --- | --- |
| [SkyView](skyview.md) | Protected released main versus newer unmerged workbench guidance |
| [Homelab](homelab.md) | Minimal main versus substantial feature-branch engineering work |
| [Nordverk and Eron](nordverk-eron.md) | Native model workflow versus existing design-only diagram/schema workflow |

## Consolidation decisions

| Finding | Framework decision |
| --- | --- |
| SkyView, Nordverk and Homelab connect accepted intent to implementation and newest evidence | Adopt the shared loop and strict scoped completion; no assertion that all gates currently pass |
| Model meaning, layout, bindings and results have different owners | Preserve one semantic source and explicit transformation boundaries |
| Homelab has managed-file provenance and conflict refusal | Use an allowlisted snapshot and lock; qualify automation before adding an updater |
| SkyView uses native lifecycle; Nordverk currently uses horizon labels | Adopt native Status where available, verified native Projects fallback; labels classify capabilities |
| SkyView active branch tightens review transitions beyond main | Record it as a proposal; adopt an explicit framework rule without claiming it is merged in SkyView |
| Homelab uses GitLab CI; other projects use GitHub workflows | Define one portable local check contract, keep provider adapters project-specific |
| Eron uses canonical Mermaid/schema artifacts and source-generating CI | Preserve its existing ownership; SysML adoption and generator commits require bounded decisions |
| Nordverk's hosted issues contradict older no-remote/no-issue prose | Prefer actual verified hosted state with capture date; leave consumer cleanup to its owner |
| All projects have different tool/product choices and operating evidence | Use core plus profiles; never generalize topology, product stack or test success |

Unresolved shared gaps are tool qualification, faithful model-derived obligation/result reporting,
proof of failure-aware CI aggregation, and a versioned reusable guidance baseline. The framework tracks
shared interfaces and qualification; existing consumer implementation issues keep their owning home.

Milestone collection reads were rejected by the connector's endpoint restrictions. Where issue objects
contained milestone assignments those were observed, but full milestone inventories were not established.
GitHub Projects fields were not inspected, so no existing Project or field setup is assumed.

These reports summarize practices only. They are private working evidence and excluded from bundles.
