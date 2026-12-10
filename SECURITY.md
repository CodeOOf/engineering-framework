# Security and public-source review

Report suspected vulnerabilities privately to the repository owner using GitHub private reporting
when enabled; otherwise use an already-established private contact channel. Do not put credentials,
customer information or unpublished project details in ordinary issues.

Use synthetic examples. Keep secrets, operational inputs, personal workstation paths and private
consumer records outside this public repository, including model metadata, patches and generated
outputs. Review the source and issue discussions as well as export selections.

The foundation gate includes bounded publication checks. They detect known prohibited patterns;
they are not a full secret scan, a rights decision or a historical disclosure clearance.
A passing export does not establish that the repository's history is safe.

## Historical disclosure

The repository changed from private to public before the v0.2.0 cleanup. The candidate removes
nonpublic source-review detail and personal references from its current tree, and sanitizes
maintained issue descriptions. Earlier commits, releases, issue edit history, caches and clones
are separate surfaces. Forward edits do not erase them.

A history rewrite changes commit identities and can invalidate signatures and release references.
No such rewrite is part of routine cleanup. Review historical disclosure privately with the owner,
and resolve any required removal before claiming complete historical clearance.
See [GitHub's removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Engineering controls

For an incident record the affected baselines, containment, fix, verification, release and recurrence
review. Rotate exposed credentials through their owning system; deleting a file is insufficient.
Use least-privilege CI, immutable action revisions, protected release refs and reviewed dependencies.
Apply [SSDF tailoring](docs/standards.md); this policy is not a full SSDF coverage claim.

On 2026-12-10 the owner accepted the identified existing historical disclosures for public retention. This limited disposition preserves signed history; it does not authorize future nonpublic additions or claim complete historical clearance.
