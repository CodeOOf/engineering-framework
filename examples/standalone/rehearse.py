#!/usr/bin/env python3
"""Exercise the manual snapshot procedure only in a disposable synthetic project."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from public_preview import load_public_files


class SnapshotDrift(ValueError):
    """The synthetic managed scope differs from its reviewed lock."""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def lock_for(payloads):
    return {name: digest(data) for name, data in sorted(payloads.items())}


def lock_text(lock):
    return "".join(f"{value}  {name}\n" for name, value in sorted(lock.items()))


def record_lock(project, lock):
    (project / ".engineering/framework.sha256").write_text(lock_text(lock), encoding="utf-8")


def put_snapshot(project, payloads):
    # This operation has no external-project argument: project is always this run's temp directory.
    for name, data in payloads.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def assert_snapshot(project, lock):
    scopes = (".engineering/framework", ".agents/skills/codeoof-project")
    actual = set()
    for scope in scopes:
        managed = project / scope
        if any(path.is_symlink() for path in (managed, *managed.parents)):
            raise SnapshotDrift("managed root or parent is a symlink")
        for folder, directories, files in os.walk(managed, followlinks=False):
            for name in directories:
                if (Path(folder) / name).is_symlink():
                    raise SnapshotDrift("managed parent is a symlink")
            for name in files:
                actual.add((Path(folder) / name).relative_to(project).as_posix())
    expected = set(lock)
    if actual != expected:
        raise SnapshotDrift("managed selection contains missing or unexpected files")
    recorded_lock = project / ".engineering/framework.sha256"
    if not recorded_lock.is_file() or recorded_lock.is_symlink():
        raise SnapshotDrift("managed lock is missing or symlinked")
    if recorded_lock.read_text(encoding="utf-8") != lock_text(lock):
        raise SnapshotDrift("managed lock differs from the accepted selection")
    for name, expected_hash in lock.items():
        path = project / name
        if any(parent.is_symlink() for parent in (path, *path.parents) if parent != project.parent):
            raise SnapshotDrift("managed file or parent is a symlink")
        if not path.is_file() or digest(path.read_bytes()) != expected_hash:
            raise SnapshotDrift("managed bytes differ from reviewed lock")


def inventory(project, managed_names):
    return {path.relative_to(project).as_posix(): digest(path.read_bytes())
            for path in project.rglob("*")
            if path.is_file() and path.relative_to(project).as_posix() not in managed_names}


def run_project_check(project):
    environment = os.environ.copy()
    # The check neither reads nor loads any external guidance or agent configuration.
    environment.pop("PYTHONPATH", None)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run([sys.executable, "-I", "-B", "check_restore.py"], cwd=project,
                            env=environment, capture_output=True, text=True)
    if result.returncode:
        raise AssertionError("synthetic restore contract check failed: " + result.stderr)
    return result.stdout.strip()


def rehearse():
    selected = load_public_files(ROOT)
    source_bytes = {name.as_posix(): path.read_bytes() for name, path in selected.items()}
    managed = {
        (name if name.startswith(".agents/skills/") else ".engineering/framework/" + name): data
        for name, data in source_bytes.items()
    }
    source_hashes = lock_for(source_bytes)
    support_names = ("VERSION", "distribution/public-files.json", "tools/public_preview.py",
                     "tools/bundle.py", "tools/publication.py",
                     "examples/standalone/rehearse.py", "examples/standalone/restore.py",
                     "examples/standalone/check_restore.py", "examples/standalone/contract.md")
    support_bytes = {name: (ROOT / name).read_bytes() for name in support_names}
    results = {}

    def refuse(label, project, lock):
        try:
            assert_snapshot(project, lock)
        except SnapshotDrift:
            results[label] = "passed"
        else:
            raise AssertionError(label + " was not refused")

    with tempfile.TemporaryDirectory(prefix="framework-adoption-") as work:
        project = Path(work) / "project"
        project.mkdir()
        for name in ("restore.py", "check_restore.py", "contract.md"):
            shutil.copyfile(Path(__file__).parent / name, project / name)
        # Exercise the task-only path before installing any guidance, adapter or adoption record.
        task_only_inputs = inventory(project, set())
        task_only_output = run_project_check(project)
        assert inventory(project, set()) == task_only_inputs
        assert not any((project / name).exists() for name in
                       (".engineering", ".agents", "AGENTS.md", "docs/framework-adoption.md"))
        results["task_only_check_without_guidance_installation"] = "passed"
        (project / "AGENTS.md").write_text(
            "# Synthetic project instructions\n\n"
            "Read contract.md and .engineering/framework/docs/core.md.\n"
            "Use the selected software/infrastructure profiles and run python3 check_restore.py.\n",
            encoding="utf-8")
        (project / "docs").mkdir()
        (project / "docs/framework-adoption.md").write_text(
            "# Synthetic adoption rehearsal\n\n"
            "Scope: checksum-bound restore; software and infrastructure guidance.\n"
            "Source: unreleased working-tree candidate, not an accepted signed release.\n"
            "Input selection digest: " + digest(json.dumps(source_hashes, sort_keys=True).encode()) + "\n"
            "The exact managed files are recorded in .engineering/framework.sha256.\n"
            "Project check: python3 check_restore.py. No external agent setup is required.\n",
            encoding="utf-8")
        protected = inventory(project, set())
        put_snapshot(project, managed)
        original_lock = lock_for(managed)
        record_lock(project, original_lock)
        assert_snapshot(project, original_lock)
        previous = Path(work) / "reviewed-previous-snapshot"
        put_snapshot(previous, managed)
        record_lock(previous, original_lock)
        assert_snapshot(previous, original_lock)
        recovery_record = {
            "schema": 1,
            "scope": "synthetic selected guidance and optional project adapter",
            "previous_managed_sha256": original_lock,
            "previous_snapshot_inventory": inventory(previous, set()),
            "protected_project_inventory": protected,
            "interruption": "one managed file written before replacing the reviewed lock",
            "operation": "restore retained previous bytes and lock; verify inventory and project check",
        }
        recovery_file = Path(work) / "recovery-record.json"
        recovery_file.write_text(json.dumps(recovery_record, sort_keys=True), encoding="utf-8")
        results["previous_snapshot_and_recovery_record_retained"] = "passed"
        results["initial_snapshot_with_license_and_optional_adapter"] = "passed"
        original_tree = inventory(project, set())
        assert_snapshot(project, original_lock)
        assert inventory(project, set()) == original_tree
        results["repeat_review_is_noop"] = "passed"
        project_output = run_project_check(project)
        results["project_restore_contract"] = "passed"

        target_name = ".engineering/framework/docs/core.md"
        target = project / target_name
        original = target.read_bytes()
        target.write_bytes(original + b"\nlocal edit\n")
        refuse("modified_file_refusal", project, original_lock)
        target.write_bytes(original)
        target.unlink()
        refuse("missing_file_refusal", project, original_lock)
        target.write_bytes(original)

        extra = project / ".engineering/framework/unreviewed.txt"
        extra.write_bytes(b"synthetic unexpected file")
        refuse("unexpected_file_refusal", project, original_lock)
        extra.unlink()
        extra_adapter = project / ".agents/skills/codeoof-project/unreviewed.txt"
        extra_adapter.write_bytes(b"synthetic unexpected adapter input")
        refuse("unexpected_adapter_file_refusal", project, original_lock)
        extra_adapter.unlink()
        recorded_lock = project / ".engineering/framework.sha256"
        recorded_lock.write_text("0" * 64 + "  unreviewed\n", encoding="utf-8")
        refuse("changed_lock_refusal", project, original_lock)
        record_lock(project, original_lock)
        recorded_lock.unlink()
        refuse("missing_lock_refusal", project, original_lock)
        record_lock(project, original_lock)
        outside = Path(work) / "same-bytes.md"
        outside.write_bytes(original)
        target.unlink()
        target.symlink_to(outside)
        refuse("symlink_file_refusal", project, original_lock)
        target.unlink()
        target.write_bytes(original)
        docs = target.parent
        held_docs = project / ".engineering/held-docs"
        docs.rename(held_docs)
        docs.symlink_to(held_docs, target_is_directory=True)
        refuse("symlink_parent_refusal", project, original_lock)
        docs.unlink()
        held_docs.rename(docs)

        target.write_bytes(original + b"\npartial update\n")
        refuse("interrupted_update_drift_detection", project, original_lock)
        retained = json.loads(recovery_file.read_text(encoding="utf-8"))
        assert retained == recovery_record
        assert inventory(previous, set()) == retained["previous_snapshot_inventory"]
        retained_bytes = {name: (previous / name).read_bytes()
                          for name in retained["previous_managed_sha256"]}
        assert lock_for(retained_bytes) == retained["previous_managed_sha256"]
        put_snapshot(project, retained_bytes)
        record_lock(project, retained["previous_managed_sha256"])
        assert_snapshot(project, original_lock)
        assert inventory(project, set(managed) | {".engineering/framework.sha256"}) == protected
        run_project_check(project)
        recovery_record["observed_recovery"] = "previous bytes, lock, protected inputs and project check passed"
        results["recovery_to_previous_reviewed_snapshot"] = "passed"

        next_snapshot = dict(managed)
        next_snapshot[target_name] += b"\nSynthetic reviewed next-revision fixture.\n"
        assert_snapshot(project, original_lock)
        put_snapshot(project, next_snapshot)
        next_lock = lock_for(next_snapshot)
        record_lock(project, next_lock)
        assert_snapshot(project, next_lock)
        assert next_lock[target_name] != original_lock[target_name]
        results["reviewed_synthetic_update"] = "passed"
        run_project_check(project)

        assert_snapshot(project, next_lock)
        put_snapshot(project, managed)
        record_lock(project, original_lock)
        assert_snapshot(project, original_lock)
        results["rollback_to_original_snapshot"] = "passed"
        run_project_check(project)
        assert inventory(project, set(managed) | {".engineering/framework.sha256"}) == protected
        results["protected_project_inputs_preserved"] = "passed"

    # Freeze all source bytes across the complete rehearsal.
    after = {name.as_posix(): path.read_bytes() for name, path in load_public_files(ROOT).items()}
    assert after == source_bytes
    results["framework_source_bytes_preserved"] = "passed"
    assert {name: (ROOT / name).read_bytes() for name in support_names} == support_bytes
    results["rehearsal_and_metadata_inputs_preserved"] = "passed"
    return {
        "schema": 1,
        "scope": "synthetic task-only use, manual snapshot and restore rehearsal",
        "status": "passed",
        "source": {
            "repository": "CodeOOf/engineering-framework",
            "version": support_bytes["VERSION"].decode("utf-8").strip(),
            "release_status": "unreleased working-tree candidate; no signed-release claim",
            "selected_file_sha256": source_hashes,
            "rehearsal_and_metadata_sha256": lock_for(support_bytes),
            "selection_digest": digest(json.dumps(source_hashes, sort_keys=True).encode()),
        },
        "checks": results,
        "recovery_record": recovery_record,
        "project_check_output": project_output,
        "task_only_project_check_output": task_only_output,
        "personal_guidance_or_agent_runtime_used": False,
        "network_or_modeling_service_used": False,
        "general_installer_qualification": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="new report file; no overwrite")
    arguments = parser.parse_args()
    output = arguments.output.absolute()
    if output.exists() or any(path.is_symlink() for path in (output, *output.parents)):
        parser.error("output must be a new regular path without symlink parents")
    result = rehearse()
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print(f"Standalone rehearsal passed: {len(result['checks'])} checks; report {arguments.output}")


if __name__ == "__main__":
    main()
