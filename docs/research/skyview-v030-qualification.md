# SkyView reference-project qualification for v0.3.0

Attempt `FRAMEWORK-Q-2026-12-11-001`, observed 2026-12-11. Fresh isolated checks used the unchanged
public inverted-pendulum project from the official SkyView v0.13.0 release. Its selected checks
passed and original strict dependency-inclusive check failed. On 2026-12-12 the owner accepted the
[bounded reference scope](../../qualification/skyview-v0.3.0/accepted-scope/public-summary.json)
using the later workbench/consumer evidence and a separately identified external native procedure.
The original attempt and its failed official verdict remain unchanged.

## Contents

- [Inputs and provenance](#inputs-and-provenance)
- [Actual results](#actual-results)
- [Library findings and verdict scope](#library-findings-and-verdict-scope)
- [Exchange API continuation](#exchange-api-continuation)
- [Selected saved-view browser review](#selected-saved-view-browser-review)
- [Native contract to numerical implementation](#native-contract-to-numerical-implementation)
- [Accepted bounded reference workflow](#accepted-bounded-reference-workflow)
- [Replay and accepted limits](#replay-and-accepted-limits)

## Inputs and provenance

The [public result](../../qualification/skyview-v0.3.0/attempt-001/public-summary.json) owns the exact
pins, result counts, portable commands and original-report hashes. The adjacent
[input manifest](../../qualification/skyview-v0.3.0/attempt-001/public-inputs.json) identifies 21 public
source/license files and their Git blobs. Raw reports remain separately retained outside public
source; the hashes do not claim those raw files are publicly downloadable.

| Input | Verified identity |
| --- | --- |
| Official tool | [SkyView v0.13.0](https://github.com/Rexus/SkyView/releases/tag/v0.13.0), source `8384bfcdf27756af7f285c1143a7efdf57e1aa6f` |
| Signed annotated tag | `09e1a0071646be139ab8c8bec0b32c976cd2758f` |
| Linux executable SHA-256 | `426fe5a0fc718f37c3e4e9e60bab90be157515f4f540a85074903ea797d21a97` |
| Formal language/library baseline | SysML 2.0 / KerML 1.0; bundle `2026-04`; Pilot `20897e3122f2c2f8b29389745f0caaaeb7c6e21a` |
| Compiled bundle lock SHA-256 | `045e140dae7f5fc36939818a8e581fd7a4f4f7ae32d9c109586fc5f441942564` |
| Runtime JAR SHA-256 | `2e09b13aec0a5c0d5e32f241bf7633edbe40a526f54add7ee369964ced4e8abb` |
| Native source fingerprint | `7ff9bc3e50b05013dd41fb73278a8a5fb1b096c39061c9358d5def7490f02396` |

All seven official release assets matched metadata digests/sizes and checksums. Cryptographic
verification passed for each artifact against one shared multi-subject attestation, with the
repository, release workflow, tag ref and source digest constrained. Each distinct artifact/bundle
pair was verified; identical result hashes identify the shared statement, not skipped checks.
The publisher's standards/performance evidence checks passed and reproduced its badge bytes.
These establish artifact provenance and the stated evidence checks, not complete language conformance.

## Actual results

| Check | Observed outcome and limit |
| --- | --- |
| Default SkyView lint | Eight files, exit 0, zero project errors/warnings; 96 standard-library errors retained |
| Strict-library lint | Same eight files, exit 1, status failed on the 96 dependency errors |
| Unresolved-type control | Nine files, exit 1 with the expected linking and occurrence-type errors |
| System Overall and Control Loop | Both freshly rendered; both settled SVG `-check` calls passed |
| Missing selected model identity | Corrected version-2 selection refused, exit 1; no SVG created |
| Direct official Pilot core | Eight byte-identical native texts, CheckMode.ALL, exit 0 and zero errors/warnings; flat temporary loader layout |
| Published numerical implementation | Nominal, disturbance and sensor-loss scenarios, declared numerical checks and component checks passed |

All 21 frozen inputs, the executable and runtime JAR remained unchanged. The first render-negative
probe used an unknown JSON field and established schema refusal only. It is retained separately
from the corrected missing-native-element probe; the earlier result was not relabeled.

The behavior check ran the published `simulation/run.py` and its source-hash-checked projection.
It did not regenerate that projection or introduce a changed contract. Rendering consistency is
distinct from independently reviewed semantics, graphical fidelity and browser navigation.

## Library findings and verdict scope

The 96 errors all use `validateAttributeUsageFeatures`, with standard-library origin: 48 inherited
`Quantities::TensorQuantityValue::orderSum` features and 48 `boundMatch` features. They are reported
at authored quantity-use locations across three public model files. The exact locations and raw
report hashes are retained in the public result.

The independently inspected [published validation report](https://github.com/Rexus/SkyView/releases/download/v0.13.0/sysml-validation.json)
has the same project fingerprint, zero project diagnostics and 96 library errors. Tagged SkyView
[verdict code](https://github.com/Rexus/SkyView/blob/v0.13.0/internal/standards/validate.go#L182-L204)
deliberately separates project and library results: default lint retains library severity, while
`-strict-library` includes those errors in the failing verdict. The tagged documentation attributes
the inherited constraints to OMG SYSML21-19. This record makes no new normative conformance claim.

The strict failure was actually executed in this attempt. A separate direct Pilot core pass does
not cancel the supplemental diagnostics. This original attempt made no source correction,
diagnostic waiver or checker modification. Its official dependency-inclusive result remains failed;
the later external derivative result below is a different identified procedure, not a replacement
verdict for the unchanged official bundle.

## Exchange API continuation

A separately retained [attempt 003](../../qualification/skyview-v0.3.0/attempt-003/public-summary.json)
used the same official release and eight native/two saved-view payloads, with a synthetic root project
manifest. ZIP import/export and two deliberate clone reimports preserved every selected payload and
declared path. A stale save returned HTTP 409 with every exported member unchanged. Unsafe ZIP import
returned HTTP 400 without adding a catalog project or escaped file. Original source was restored.
The temporary owned listener was stopped and verified closed; no shared workspace or consumer changed.

The first attempt in that continuation omitted the root manifest and stopped at its filename check.
The [tagged importer](https://github.com/Rexus/SkyView/blob/8384bfcdf27756af7f285c1143a7efdf57e1aa6f/internal/projects/archive.go#L19-L73)
deliberately removes a common enclosing ZIP folder; its own root project manifest prevents removal
of a meaningful model subdirectory. That unsuccessful fixture attempt remains separate from the
corrected pass. No model/view payload or product implementation was changed to obtain acceptance.

These are API source/view-file preservation checks. They do not prove browser navigation, rendered
layout parity, native exchange semantics, in-place identity synchronization or a changed contract
through implementation. The prior 96-error strict-library failure on the official baseline remains
unsatisfied by this API attempt.

## Selected saved-view browser review

The separate [attempt 004](../../qualification/skyview-v0.3.0/attempt-004/public-summary.json)
opened the unchanged public fixture in the built-in browser using the same official release.
System Overall displayed its three selected nodes with the expected containment and subsystem
types. Control Loop displayed its seven parts and seven named connections in the saved arrangement.
For one selected part in each view, properties showed the expected qualified identity and type;
Show in Code reached the matching source breadcrumb and declaration. Manual AX and screenshot
review supports those selected routes and populated layouts, not pixel-exact parity or every route.

Selection/navigation did not edit source or layout. Export after review preserved all ten model
and saved-view payloads byte-for-byte. The owned server exited cleanly and its listener closed.
Native viewpoint execution, changed-contract propagation and the strict-library gate were not
cleared by this browser review.

## Native contract to numerical implementation

The isolated [attempt 005](../../qualification/skyview-v0.3.0/attempt-005/public-summary.json)
changed only the public example's native `PendulumParameters::forceLimit` from 15 N to 12 N,
preserving the other native contracts and acceptance criteria. The real published exporter and
projector regenerated the numerical input; only that limit and the source fingerprint changed.

| Check | Actual result |
| --- | --- |
| Unchanged 15 N baseline | Full numerical caller passed; command reached 15 N |
| Changed native source with stale projection | Refused by the existing stale-input guard |
| Regenerated 12 N input and clean implementation | Initial and final full calls passed; command stayed at 12 N |
| Real limiting expression deliberately kept at 15 N | Refused by nominal/disturbance limit checks; observed command reached 15 N |
| Restoration | Exact clean code restored; final report hash equals the initial clean report |

All declared scenario, numerical and component checks were evaluated; fifteen child commands had
no timeout. Baseline, original inputs and the complete installed toolchain remained unchanged.
Both eight-file native project checks passed with zero project diagnostics, while both strict
checks failed on the exact retained 96 library errors. This proves bounded native-parameter
propagation and refusal sensitivity through the actual numerical consumer. This attempt did not qualify
changed-contract publication through the graphical tool, native exchange/viewpoint execution,
a real consuming project, physical hardware or hosted checks for this derivative. Later graphical
publication evidence is recorded separately below.

## Accepted bounded reference workflow

The owner accepted the [combined reference scope](../../qualification/skyview-v0.3.0/accepted-scope/public-summary.json)
on 2026-12-12. The official v0.13.0 workbench supplied actual Properties value editing from 15 N to
12 N, Save, Show in Code and UI ZIP export/import. The reopened populated clone showed the same
qualified attribute, type and saved value. Its twenty non-manifest project payloads were retained
subject to the declared value change; project-name metadata was recorded separately. Properties
concurrency is not qualified. The exact exported closure reached the real published exporter,
projector and numerical caller, whose declared scenario, numerical and component checks passed.
Earlier wrong-limit controls were reused only after matching recorded material identities.

A passive comparison of retained source-equal 12 N candidate and UI-clone native exports preserves
these selected native identities and resolutions:

| Qualified identity | Native kind | Owner | Resolved native type |
| --- | --- | --- | --- |
| InvertedPendulum::Experiment::mechanics | PartUsage | InvertedPendulum::Experiment | PendulumMechanics::Assembly |
| InvertedPendulum::Experiment::control | PartUsage | InvertedPendulum::Experiment | PendulumControl::ControlLoop |
| PendulumParameters::forceLimit | AttributeUsage | PendulumParameters | ISQMechanics::ForceValue |

This compares the three selected native identities, not stable session UUIDs or complete graph
isomorphism. The workbench's ISQ::ForceValue alias remains distinguished from the native target.
Earlier API projection responses are not relabeled native clone-comparison evidence.

The external native procedure combines a derived Pilot 0.59.0 checker with a separately corrected
formal SysML 2.0 / KerML 1.0 library. It preserves the two affected assertions' native types,
supertypes, specializations, owners, memberships, polarity, bodies and operands except intended
composition/reference flags. All eight original true/false predicate cases passed with actual
native equality/addition/size/dot operands observed. An invalid direct-order override remained
refused without unrelated findings. Both complete eight-file 15 N and 12 N project/import closures
reported zero project/library errors and native warnings. Complete 117-file library inputs were
supplied; no independent validation of every library file or standards certification is claimed.

Exact external identities and replay material are retained with the reviewed evidence. This
summary distributes no checker or library and claims no public artifact download. The external
candidate is not an official bundle, stock CLI result, required Framework checker or consumer
installation. The original official strict failures, stock unresolved values, optional-library
warnings and earlier unsuccessful attempts remain retained.

## Replay and accepted limits

Use the pinned public sources, an independently verified official executable and the matching
installed toolchain. Choose fresh isolated output paths. The public result provides the actual
portable command forms for its official role; preserve successful and unsuccessful reports before
another attempt. The external procedure retains its own identity and scope rather than rewriting
the official bundle's metadata. Projects select their own supported tools; the Framework's manual
path and standalone example require no experimental checker, personal agent or live service.

[Framework #7](https://github.com/CodeOOf/engineering-framework/issues/7) owns hosted tracking of
the accepted bounded reference outcome. Its scope is the selected views, three native identities,
actual Properties/ZIP publication, external native procedure and numerical caller described above.
Broader layout/navigation, generalized native interchange/KPAR, in-place identity synchronization,
native viewpoint/expose/condition execution and actor/branching claims remain unsupported. No
automatic invariant enforcement or another project's adoption follows from this acceptance.

The earlier optional SYSMOD qualification and its 17 cast warnings were not retested or cleared.
No consumer, application source, shared service, credential or dependency installation changed.
The remaining infrastructure, cross-domain, source/integration/tag and publication gates still
apply to [v0.3.0 preparation](../releases/v0.3.0.md); the tool outcome alone does not release it.
