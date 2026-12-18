# Review public source and exports

The framework source repository is public. Review every source change, issue, release asset and
export for public suitability. The [public file selection](public-files.json) creates a smaller
reader-facing tree; it does not make excluded source files or Git history private.

## Prepare a local preview

From the framework root in Linux, choose a new output directory under `artifacts/`:

```sh
mkdir -p artifacts
python3 tools/public_preview.py artifacts/public-preview
python3 tools/check.py --root artifacts/public-preview --docs-only
```

Open the preview's `README.md` and follow its quick start, manual adoption and update routes. Check
selected content and source-only links. Original framework material must carry the approved
[MIT license](../LICENSE), [rights boundary](../RIGHTS.md) and
[third-party notices](../THIRD_PARTY_NOTICES.md).

## Review the whole publication

1. Check both the source diff and exported trees. Exclude credentials, operational inputs, private
   consumer details, personal machine paths and dependencies on personal agent installations.
2. Keep raw confidential evidence outside the public source tree. Publish only reviewed summaries
   bound to portable commands, public source identities and retained report hashes. An excluded
   archive path is not a confidentiality control for the public repository.
3. Exercise the [standalone synthetic example](../examples/standalone/README.md) with no personal
   guidance or live tool service. Inspect the optional project adapter and retain a complete manual
   path. The synthetic result does not qualify every real project, tool or modeling construct.
4. Compare the bundle and public preview independently with their selections. Retain the license
   and notices, check local links and verify the included quick start from the exported tree.
5. Review the acceptance record for the intended release: current
   [v0.5.0 preparation](../docs/releases/v0.5.0.md), published
   [v0.4.0](../docs/releases/v0.4.0.md), [v0.3.0](https://github.com/CodeOOf/engineering-framework/releases/tag/v0.3.0) and historical
   [v0.2.0 evidence](../docs/releases/v0.2.0.md) remain distinct. Publish only after the reviewed
   signed source, hosted checks, immutable tag and release assets have been verified and accepted.

## Preserve release and history evidence

Keep historical release commits, tags and asset hashes unchanged. Record the current repository
visibility separately from conditions observed at an earlier release.

A forward cleanup does not remove previously published material from Git history, cached views,
issue revisions or existing clones. The [security policy](../SECURITY.md) owns disclosure handling.
Do not claim historical erasure from a passing source scan or export check. History changes require
a separate coordinated decision; this review does not rewrite signed history.
