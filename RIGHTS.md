# Rights and distribution boundary

Copyright (c) 2026 CodeOOf. All rights reserved in original framework content.
No public license or external redistribution grant is provided by this foundation.
Existing third-party rights remain with their owners.

This private repository may contain practice summaries derived from authorized read-only inspection.
Research records and consumer references are excluded from distribution bundles. Do not copy consumer
implementation, operational data or confidential rationale into shared templates.

For v0.1.0, the owner authorized private use and internal distribution of original allowlisted
framework material within CodeOOf-owned projects on 2026-12-05. The selected files remain those in
`distribution/files.json`. Public redistribution and unrelated employer/client use need separate
rights-holder authorization. Existing third-party rights and notices remain applicable.

Before distribution outside the private authorized context, the owner must select the exact files,
check their provenance and third-party obligations, and record a suitable scoped grant. A public
consumer must not publish closed-source framework material or depend on access to this private repo.

Upstream SYSMOD code is referenced, not vendored. Its repository advertises Apache-2.0; importing an
exact version later requires checking that version's license, notices and incorporated materials.
Books, standards, websites and generated outputs may have separate rights. This repository does not
relicense consuming projects, third-party libraries or the engineering concepts described here.

For component intake, record source, exact version/hash, purpose, license/edition, commercial and
redistribution permissions, transitive/bundled terms, required notices, security/maintenance health,
owner and review trigger. Prefer suitable maintained permissive options without mandatory subscriptions.

## Foundation dependency intake

Checked 2026-12-05: the single external CI action is `actions/checkout` v7.0.1 at full commit
`3d3c42e5aac5ba805825da76410c181273ba90b1`. Its exact-revision
[license](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE)
is MIT; its [action definition](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml)
declares Node 24. It is the maintained official GitHub checkout action, invoked with read-only contents
permission and credential persistence disabled. It is referenced by hash, not copied into a bundle.
Review updates for source, bundled/transitive dependencies, security advisories and runner compatibility;
this initial intake is not a full transitive audit. No self-hosted runner or paid feature is required
by the local checks. Private hosted Actions availability/usage remains subject to the actual account.
