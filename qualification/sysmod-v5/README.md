# Optional SYSMOD qualification research

These public records summarize bounded checks of an optional methodology library. They are not a
framework runtime dependency, a full SysML/SYSMOD conformance claim or a consumer adoption approval.

- [Upstream intake lock](../../libraries/sysmod/lock.json) pins release 5.1.8 and acquired hashes.
- [Current public summary](record.json) describes the separate derivative's static pass.
- [Candidate manifest](candidates/native-002/manifest.json) pins exact patches and source hashes.
- [Warning ledger](warnings-005.json) preserves 17 unresolved executable-viewpoint claims.
- [Historical attempts](../../docs/research/sysmod-v5.md) preserve timeouts, failed gates and
  disqualified permissive toolchains.

The JSON summaries have new identities and original-record hashes. Raw diagnostic reports, command
records and machine-specific evidence remain separately retained. A report hash identifies retained
bytes; this tree does not claim those raw reports are downloadable or publicly independently audited.

## Repeat the bounded SkyView static gate

Use Linux with a verified checkout of upstream commit
`34866a076ec17e7afc4607854562b041160b7226` and the exact tool/library baseline in
[attempt-005](attempt-005.json). Supply your own paths through the parameters below.
The source build reports `v0.13.0 Unofficial`; do not substitute a similarly named release.

From this framework root, use a new output directory. First compare the three source hashes and
Apache license against the intake lock. Then replay the cumulative patch:

```sh
: "${SYSMOD_SOURCE:?set the verified upstream checkout}"
: "${SKYVIEW_BIN:?set the pinned SkyView executable}"
: "${TOOLCHAIN_DIR:?set the pinned formal 2026-04 toolchain}"
mkdir -p artifacts
mkdir artifacts/sysmod-native-002
cp "$SYSMOD_SOURCE/SYSMOD.sysml" "$SYSMOD_SOURCE/MBSEMethodology.sysml" \
   "$SYSMOD_SOURCE/SYSMODMethodology.sysml" "$SYSMOD_SOURCE/LICENSE" artifacts/sysmod-native-002/
patch -d artifacts/sysmod-native-002 -p1 < qualification/sysmod-v5/candidates/native-002/cumulative-fix.patch
sha256sum artifacts/sysmod-native-002/*.sysml artifacts/sysmod-native-002/LICENSE
sha256sum "$SKYVIEW_BIN" "$TOOLCHAIN_DIR/kernel.jar"
```

Compare every digest to the candidate manifest and tool pins before running:

```sh
SKYVIEW_OFFLINE=1 "$SKYVIEW_BIN" lint \
  -project-dir artifacts/sysmod-native-002 -timeout 5m \
  -report artifacts/sysmod-native-002-report.json -toolchain "$TOOLCHAIN_DIR"
```

Expected implemented static result: all three files checked, zero errors, 17 visible cast warnings
and no official-library findings. Keep a fresh report and separate new attempt if the result differs.
Direct Pilot `CheckMode.ALL` was an independent retained probe, not an installed tool in this repository.
These commands do not execute viewpoints, simulate behavior or qualify API exchange.
