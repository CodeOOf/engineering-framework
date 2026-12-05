# Security

Keep the repository private. Report a suspected vulnerability privately to the repository owner using
GitHub private reporting when enabled; otherwise use an already-established private contact channel.
Do not post exploit details, credentials or customer information in ordinary issues.

For a material incident, record affected baselines, containment, fix, verification, release and review
of recurrence. Rotate exposed credentials through their owning system; deleting a file is insufficient.

Use least-privilege CI permissions, immutable third-party action revisions, protected release refs and
reviewed dependency updates. Keep secrets outside source, models, images, examples and generated artifacts.
Use synthetic examples and identify inputs that cannot be published.

Root causes and exceptions belong in the owning project. Apply the SSDF tailoring in
[standards](docs/standards.md); this document does not establish full SSDF coverage.
