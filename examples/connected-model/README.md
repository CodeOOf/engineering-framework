# Connected system model qualification

This synthetic example exercises the [connected-model method](../../docs/core.md#one-system-one-connected-model).
Start at the [architecture entry](architecture/README.md) and read the two native `.sysml` sources.
They describe one selected station, with shared definitions, separate occurrences and value-bound references.
The probe checks this fixture's accepted identities; it is not a general duplicate detector or connectivity product.

## Run in Linux

Prerequisites are Python 3.11+, the exact existing formal toolchain and OpenJDK 21 identified by
[runtime-pins.json](runtime-pins.json). The toolchain contains `kernel.jar`, `release.json` and the
117-file `sysml.library/` tree. It uses stock Pilot 0.59.0 classes with the previously qualified
dependency repack, not a private evaluator correction or an unchanged publisher JAR. Dependencies
are used locally and are not distributed with this example. Another runtime requires a reviewed pin
and a new qualification; this command installs nothing and does not change the supplied toolchain.

From the framework root, supply the existing toolchain and JDK directories and a new output path:

```sh
python3 -B examples/connected-model/qualify.py \
  --toolchain "$TOOLCHAIN" --jdk "$JDK" \
  --output artifacts/connected-model-run-001
```

The driver checks runtime hashes before compiling, refuses an existing output, and creates isolated
source copies. It starts one bounded native process at a time, retains stdout/stderr and process
cleanup observations, and checks inputs again afterward. Missing tools, changed pins, timeouts,
unexpected diagnostics or an incorrect refusal make the gate fail. Ambient Java options are refused.
Select a quiet Linux validation window; the recorded run also uses an external memory/network limit.

## Claims and controls

The declared root is `Fixture::context::station`. Expected occurrence bindings come from the native
intent and explicit test oracles, not an observed export copied back as the expectation. The probe
uses the native metamodel, not a custom SysML text parser. Mutation text only prepares isolated test inputs.

| Case | Expected native validation | Expected bounded semantic result |
| --- | --- | --- |
| Baseline and final | Pass | All selected elements have justified paths; both consumers share the primary occurrence |
| Selected package-level orphan | Pass | Refuse a disconnected selection; package membership cannot supply the path |
| Second input bound to same-typed spare | Pass | Refuse the wrong occurrence binding and expose the changed incoming impact |
| Spare typed by an unintended copied definition | Pass | Refuse departure from the independently specified authoritative type |
| Unknown resource type | Refuse unresolved reference | Do not evaluate connectivity after native failure |
| Four fresh corrected copies | Pass | All bounded oracles pass again |
| Existing plural source layout | Pass | Same semantics without a directory migration |
| Third consumer configuration | Pass | Distinct occurrence, shared type/binding and all three incoming impacts |

Actual graph evidence preserves native composition/reference-role, typing, specialization,
redefinition and fixed reference-value directions. Provider traversal reaches the declared external
boundary; peer references demonstrate cycle-safe navigation, not valid operating behavior. The
unselected alternative remains outside the selected design. No arbitrary direct root links are added.

`CheckMode.ALL` runs on every fixture resource with the complete affected native files indexed before
validation. All findings returned for those resources are retained. The loaded-resource inventory and
runtime class hashes are recorded. This is not a separate validation of every library declaration,
automatic invariant execution, simulation, view rendering, consumer adoption or hosted CI proof.
No renderer is required for the native checks; graphical presentation needs separate qualification.

The [v0.4 record](../../docs/releases/v0.4.0.md) owns the current qualification result and release gaps.
Raw local evidence stays under the chosen ignored `artifacts/` directory; publish only reviewed,
portable synthetic summaries. The example is source-only and excluded from guidance bundles.

## Check presentation independence

After the native qualification above completes, use that complete retained output directory:

```sh
python3 -B examples/connected-model/check_projection.py \
  --native-evidence artifacts/connected-model-run-001 \
  --output artifacts/connected-model-projection-001
```

The checker verifies the complete native suite, exact source/runtime pins, reports and case-copy
hashes. Fresh qualified suites use their own report hashes and are identified separately from the
recorded historical suite; no owner-held evidence path is required. Native inputs remain unchanged.

The deliberately limited structural picture supports directly owned composite parts and explicitly
omits six reference-value bindings. The baseline and wrong-binding pictures are identical while
the native verdicts differ. Unsupported relationships remain in the native sources and evidence;
picture equality cannot make the wrong binding acceptable. This is a synthetic omission test,
not qualification of a particular modeling tool or SysML graphical conformance.

The [reviewed result](../../qualification/connected-model-v0.4.0/projection-summary.json) and
[representative limited SVG](../../qualification/connected-model-v0.4.0/limited-projection.svg)
retain that boundary. Fifteen integrity regressions reject drift, incomplete suites, unexpected
findings and unsafe output. Run them with the existing Linux test discovery:

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

## References

- [Pinned official Pilot API](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/blob/20897e3122f2c2f8b29389745f0caaaeb7c6e21a/org.omg.sysml.interactive/src/org/omg/sysml/interactive/SysMLInteractive.java).
- [Formal SysML 2.0 specification](https://www.omg.org/spec/SysML/2.0/Language/PDF), especially parts, references and feature values.
