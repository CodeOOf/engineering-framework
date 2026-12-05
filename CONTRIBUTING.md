# Contributing

Start with one observed engineering problem and a small change that another project could reuse.
Read the [source review](docs/research/README.md) before introducing a competing convention.

1. Identify the capability and observable outcome in an issue using the engineering-change template.
2. Read the affected core/profile and identify consumer compatibility and confidentiality impact.
3. Use a short-lived `codex/<topic>` branch for agent work, or the project's accepted branch convention.
4. Update the owning guidance, examples and checks together. Record a material choice in a decision record.
5. Run `python3 tools/check.py` in Linux and retain relevant output. Review first-use and upgrade paths.
6. Submit a focused PR with evidence, limitations and the matching issue reference.

Use Conventional Commits. Preserve signed-commit policy and the human commit/push handoff. Do not
force-push shared baselines. Do not require a second human reviewer when only one engineer is available;
record the owner's acceptance and use independent automated checks where useful.

New dependencies require an exact-version, commercial-use and license review. No upstream book,
standard, private project source or prompt library is copied merely because it can be read.
