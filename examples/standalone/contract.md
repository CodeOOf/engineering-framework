# Synthetic restore contract

This is a deliberately small, unmodeled contract for learning the framework adoption procedure.

Given a synthetic backup and an accepted SHA-256, restore its exact bytes to a new destination.
A checksum mismatch must refuse before creating the destination. An existing destination must
remain unchanged. The source backup must remain unchanged in every case.

The local and CI check is `python3 check_restore.py` from the synthetic project's root.
This example does not qualify production backup/recovery, native SysML or graphical tool behavior.
