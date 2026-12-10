# Review of all 17 candidate warnings

Recorded 2026-12-10. The [17-entry public ledger](../../qualification/sysmod-v5/warnings-005.json)
retains each candidate location, native viewpoint/constraint identity, allowed types and direct
satisfying views. It is a sanitized summary with its own hash, not the original raw audit.
Original native facts and reports were preserved separately.

**Disposition: reviewed, unresolved for executable viewpoint claims.** None is suppressed, resolved
or waived. These warnings do not negate the separately recorded zero-error static validation result.

## Shared evidence and meaning

All occurrences are `validateOperatorExpressionCastConformance`, with message
“Cast argument should have conforming types”, in candidate `SYSMODMethodology.sysml`
SHA-256 `a407b3b2078cd04c4763d5cffc3df79bba56417ed1d733453fecb6cba3b92977`.
They match the connector candidate after translating the three notice lines.

Every inspected native reference resolves to its own viewpoint's `theView` subject, typed
`Views::View`. Every cast result has reflective type `SysML::Systems::ViewUsage`.
Native type/reference evidence has SHA-256
`cd2753f71c61d1646263737f84af47981a4412257d2cbb1b9ef3ab2b25978287`.
It establishes no value or exposure execution result.

The pinned checker warns when neither direction of its type-conformance comparison is found;
its fuller cast validation remains marked TODO. The warning's name alone is not proof of a formal
language violation or universal cast failure [1].

Semantic views and reflective model-element metadata are distinct concepts [2][3]. KerML `as`
filters values by classification. An empty cast or exposure may make a later `forAll` true without
examining any intended element. Thus neither a true predicate without its actual input set nor a
successful drawing establishes viewpoint enforcement [4][5].

## Individual occurrences

Candidate line numbers refer to the exact source hash above. The ledger owns each allowed set and
native constraint identity; all rows retain the shared unresolved disposition.

| ID | Viewpoint | Line:column |
| --- | --- | --- |
| W01 | Agreement | 1794:18 |
| W02 | Portfolio | 1809:32 |
| W03 | Quality | 1819:18 |
| W04 | Project | 1835:38 |
| W05 | Process | 1843:32 |
| W06 | Risk | 1853:18 |
| W07 | Configuration | 1865:18 |
| W08 | ProblemSolution | 1882:18 |
| W09 | Requirements | 1894:18 |
| W10 | Architecture | 1909:18 |
| W11 | SpecificationTree | 1925:18 |
| W12 | TradeOff | 1938:18 |
| W13 | Interface | 1950:18 |
| W14 | Verification | 1963:18 |
| W15 | Validation | 1975:18 |
| W16 | UseCase | 1987:18 |
| W17 | Maintenance | 1999:18 |

## Evidence required before clearing a claim

For each viewpoint/view included in a future qualified scope:

1. Bind the real subject and record classification, cast values and exact exposed IDs.
   Prove at least one nonempty eligible exposure and exercise the allowed branches actually used.
2. Expose a known unrelated native element and prove the actual retained constraint refuses it for
   the intended forbidden-content reason.
3. Exercise a wrong subject; refuse its binding or use an explicit guard. Vacuous truth is insufficient.
4. Execute the real exposes and inherited filters for a claimed native view; record meaningful
   included and excluded identities.
5. Bind results to exact source and tool hashes. If execution is unimplemented or unavailable,
   retain the gap rather than suppressing the warning or substituting a hand-authored exposure list.

A narrower adopted scope need not instantiate every optional viewpoint. Excluding a claim from a
release scope is not a waiver or a passing result for that claim.

## References

1. [Pinned Pilot cast warning](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/blob/20897e3122f2c2f8b29389745f0caaaeb7c6e21a/org.omg.kerml.xtext/src/org/omg/kerml/xtext/validation/KerMLValidator.xtend#L1246).
2. [Pinned ViewpointCheck subject](https://github.com/Systems-Modeling/SysML-v2-Release/blob/9baca5908ca28b53da085de69336fde48420ea8f/sysml.library/Systems%20Library/Views.sysml#L53).
3. [Pinned reflective ViewUsage](https://github.com/Systems-Modeling/SysML-v2-Release/blob/9baca5908ca28b53da085de69336fde48420ea8f/sysml.library/Systems%20Library/SysML.sysml#L515).
4. [OMG KerML 1.0](https://www.omg.org/spec/KerML/1.0/PDF), section 7.4.9.2,
   and [pinned cast evaluator](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/blob/20897e3122f2c2f8b29389745f0caaaeb7c6e21a/org.omg.sysml/src/org/omg/sysml/expressions/functions/base/AsFunction.java#L31).
5. [Pinned forAll evaluator](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/blob/20897e3122f2c2f8b29389745f0caaaeb7c6e21a/org.omg.sysml/src/org/omg/sysml/expressions/functions/control/ForAllFunction.java#L35).
