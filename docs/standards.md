# Standards and method tailoring

Reference status rechecked 2026-12-12 against the primary sources below. This is a practical, topic-level tailoring based on
published abstracts, status pages and publicly available guidance. Licensed ISO/IEEE texts were not
obtained or audited clause by clause. No formal compliance, certification or complete coverage is claimed.

## Tailoring register

| Reference baseline | Application and reason | Initial artifact/evidence | Deferred assessment |
| --- | --- | --- | --- |
| ISO/IEC/IEEE 15288:2023 [1] | System lifecycle context, stakeholder needs, risk, integration, V&V and configuration; scale activities to each slice | Core loop, adoption record, decision and acceptance templates | Complete process/outcome mapping and contractual applicability |
| ISO/IEC/IEEE 12207:2026 [2] | Software acquisition, development, operation, maintenance and retirement; integrate software profile into system context | Software profile, change/rollback and dependency review | Licensed-text review; project lifecycle and supplier evidence |
| ISO/IEC/IEEE 42010:2022 [3] | Make architecture descriptions answer identified stakeholder concerns with deliberate views and correspondence | Core ownership/view rules; systems profile | Formal viewpoint/AD completeness and conformance assessment |
| ISO/IEC/IEEE 29148:2018 [4] | Clear obligations, responsible subjects, observable criteria and traceability | Verification contract and change template | Complete information-item/requirement-quality audit |
| ISO/IEC 25010:2023 [5] | Select relevant product quality concerns and measurable criteria rather than a universal checklist | Software quality/risk selection in profile | Project-specific measures and coverage; no use of obsolete 2011 model as current |
| NIST SP 800-218, SSDF 1.1 final [6] | Prepare organization, protect software, produce well-secured software and respond to vulnerabilities | Roles, security policy, component intake, pinned CI and release review | Practice/task coverage and actual implementation/evidence audit |
| SysML 2.0 and KerML 1.0 [7][8] | Native semantics and libraries for modeled scope; exact tools must declare their supported subset | Native parser and semantic review gate | Qualification of each tool/library release and project model |
| SYSMOD v5 [9][10] | Goal/context-led, iterative context/specification/architecture/V&V method with bounded recursive refinement | Core engineering loop and systems profile | Pin and validate any imported library; no method/library conformance claim |

12207:2026 is published and replaces the 2017 edition. 29148:2018 remains published; a DIS successor is
under development [4]. SSDF 1.2 Rev.1 is an initial public draft [11]; it is monitored, not silently
substituted for the final 1.1 baseline. Recheck status before each framework minor release.

SYSMOD's library repository identifies Apache-2.0 [10]. No library, AI prompts, book text or standard
text is copied into this foundation. Native library adoption requires exact version, rights review,
full import validation and semantic checks. The present process uses original tailored guidance.

## Optional native methodology intake

For the selected guidance scope, the [native MBSE conventions](native-mbse.md) distinguish native
actor/stakeholder memberships, context-relative methodology labels and graphical presentation.
The [optional SYSMOD lock](../libraries/sysmod/lock.json) identifies release 5.1.8 at full source
`34866a076ec17e7afc4607854562b041160b7226`, its three-file native dependency closure and Apache-2.0
license. The upstream commit is unsigned; the lock supplies independently checked file hashes.
Its metamodel declaration and absent upstream checksums do not prove compatibility. View definitions
are now in `SYSMODMethodology`; the views website is an evolving, separately versioned explanation.

Native validation, metadata/binding semantics, view selection, notation, exchange and conformance
are separate claims. The lock is candidate intake data, not library or consumer approval. Library
distribution must preserve the license, relevant source notices, modified-file notices where needed,
and applicable NOTICE material if supplied. Book, website, editor and AI-prompt rights are separate.
The guidance payload includes no upstream model source, prompt library or licensed standards text.

Agile MBSE, Architecture as Code and Roadmap as Code describe the working approach here: small connected
iterations, versioned engineering sources, reproducible derived views and issue-linked release intent.
They do not establish another mandatory artifact stack or a separate standards compliance badge.

## References

1. [ISO 15288:2023](https://www.iso.org/standard/81702.html).
2. [ISO 12207:2026](https://www.iso.org/standard/90219.html).
3. [ISO 42010:2022](https://www.iso.org/standard/74393.html).
4. [ISO 29148:2018 and successor status](https://www.iso.org/standard/72089.html).
5. [ISO 25010:2023](https://www.iso.org/standard/78176.html).
6. [NIST SSDF 1.1 final](https://csrc.nist.gov/pubs/sp/800/218/final).
7. [OMG SysML 2.0](https://www.omg.org/spec/SysML/2.0).
8. [OMG KerML 1.0](https://www.omg.org/spec/KerML/1.0).
9. [MBSE4U SYSMOD v5](https://mbse4u.com/sysmod/).
10. [SYSMOD v5 library and license](https://github.com/MBSE4U/sysmod-sysmlv2).
11. [NIST SSDF 1.2 initial public draft](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd).
