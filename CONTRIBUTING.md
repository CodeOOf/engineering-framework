# Contributing

Start with one observed engineering problem and a small change that another project could reuse.
Read the [common core](docs/core.md), relevant profiles and [public source review](docs/research/README.md).

1. Identify the capability and observable outcome in an issue using the engineering-change template.
2. Review affected contracts, project compatibility, rights and public disclosure.
3. Use a short-lived branch and preserve existing uncommitted work.
4. Update owning guidance, examples and checks together; record significant decisions and limits.
5. In Linux run `python3 tools/check.py` and `python3 -B -m unittest discover -s tests`.
   Review the first-use, update and rollback paths affected by the change.
6. Submit a focused PR with evidence, limitations and the matching issue reference.

Use Conventional Commits and signed commits. Agents prepare the reviewed changes and signed
commit/push commands when a handoff is requested; the human executes them. Do not disable signing,
force-push shared baselines or automatically commit generated source.

Contributions to original framework content use the repository's [MIT license](LICENSE); preserve
[third-party notices](THIRD_PARTY_NOTICES.md). Do not copy upstream books, standard text, private
project material or prompt libraries merely because they can be read.

The framework must work without personal agent installations, private source access or a running
modeling server. Optional adapters must point to the project's adopted baseline and local checks.
