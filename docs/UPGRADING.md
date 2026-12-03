# Upgrading a managed PLC skill

Use the checkout of the version you intend to install. First run `python skills/project-lifecycle/scripts/plc.py update --host codex --scope project --root <project-path> --dry-run`. The command validates the current managed files and refuses an apparent version downgrade. Run without `--dry-run` after reviewing the source and target. It preserves the prior installation as `project-lifecycle.backup` alongside the new skill; a preexisting backup blocks another update so it cannot be overwritten.

If an update fails, inspect both the active skill and backup. Do not remove the backup before validating the new agent session. The current development implementation does not yet prove rollback under every interruption, especially process termination and filesystem races; this remains a release blocker.
