# Standalone adoption rehearsal

Run from the framework root in Linux with Python 3.11 or later:

```sh
python3 examples/standalone/rehearse.py --output artifacts/standalone-adoption.json
```

The check first runs the project's normal restore check with no guidance snapshot, optional agent
adapter, `AGENTS.md` or adoption record, and proves the project bytes unchanged. This demonstrates
that the normal check can run without guidance installation; it does not verify a task's method
selection or exercise an agent runtime. It then copies the current public guidance selection, runs
the project-owned [restore check](check_restore.py) against its [accepted contract](contract.md),
and verifies the snapshot's update/refusal/rollback procedure. It uses no personal instructions,
agent runtime, credentials, network or modeling server.

The report records actual selected-file hashes and labels them as an unreleased working-tree
rehearsal. It is not proof of a signed release, a general installer or a consumer adoption.
The [restore implementation](restore.py) and [rehearsal entry point](rehearse.py) are part of this example.

Follow the [adoption guide](../../docs/adoption.md) for a real project. Select a verified release,
full source commit, profiles and project-owned checks. An optional project-local adapter can assist
a compatible agent; ordinary manual use is supported.
