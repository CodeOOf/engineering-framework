# Review the public edition

The public preview is the CodeOOf method, a quick-start path, reusable records and a project-scoped
Codex skill. The [file selection](public-files.json) defines the proposed tree.

## Make a local preview

From the framework root in Linux, choose a new output directory under `artifacts/`.

```sh
mkdir -p artifacts
python3 tools/public_preview.py artifacts/public-preview
python3 tools/check.py --root artifacts/public-preview --docs-only
```

Open the preview's `README.md` and walk the quick start. Check the file contents and paths for
private links, implementation details and operational inputs. Validate the skill and project
`AGENTS.md` in a fresh Codex session without personal guidance. Use a synthetic project to test
the chosen model and check path.

## Approve and publish

1. Review the exact public tree and provenance with the rights owner. Agree on the copyright
   holder and scoped grant. [MIT](https://opensource.org/license/mit) is proposed for original
   framework content and permits copying and adaptation with the required notice.
2. Put the approved license at the root of the public tree and retain applicable third-party
   notices. SkyView is referenced as the architecture tool under its own
   [MIT license](https://github.com/Rexus/SkyView/blob/v0.9.0/LICENSE).
   The [standards register](../docs/standards.md) identifies the referenced methods and their terms.
3. Start a new public repository from the reviewed tree with fresh history. After owner approval,
   verify the public source revision, release and downloaded contents. Keep the private repository
   and its issues, research, evidence and history private.

The preview remains covered by the [current rights policy](../RIGHTS.md).
