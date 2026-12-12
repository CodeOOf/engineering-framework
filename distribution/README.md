# Framework guidance bundle

This bounded snapshot contains the common method, verification guidance, standards references,
systems/software/infrastructure profiles and reusable records. Start at `docs/core.md`, select profiles
for the adopted scope and use only the records needed for the current change.

Original framework content in this snapshot is supplied under `LICENSE` (MIT), with `RIGHTS.md` and
`THIRD_PARTY_NOTICES.md`. Retain the applicable notices when copying or adapting it. Third-party
methods, specifications and libraries retain their own terms.

The source repository's [adoption procedure](../docs/adoption.md) describes selection, drift refusal,
reviewed updates and rollback. This bundle does not supply an installer, project CI or live modeling
tool. The consumer keeps its own contracts, implementation, backlog and acceptance decisions.

The archive's `manifest.json` records the supplied source commit, version, license and per-file hashes.
Reconcile them with the clean reviewed source baseline before acceptance. A manifest is not a
signature or proof that the supplied revision is authentic. Working-tree `-dev` exports are unreleased
rehearsals. Record the selected paths and profiles in the consumer's adoption record and hash lock.

No private repository, personal agent configuration or credential is needed to use the guidance.
An optional project-scoped adapter may be copied separately from the same reviewed public baseline.
