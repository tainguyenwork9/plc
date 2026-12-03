# Upgrading a managed PLC skill

Use the checkout of the version you intend to install. First run `python skills/project-lifecycle/scripts/plc.py update --host codex --scope project --root <project-path> --dry-run`. The command validates the current managed files and refuses an apparent version downgrade. Run without `--dry-run` after reviewing the source and target. It preserves the prior installation as `project-lifecycle.backup` alongside the new skill; a preexisting backup blocks another update so it cannot be overwritten.

The new package is staged and checked before the old directory moves to `.backup`. If an update is interrupted after that move, running `update` again with the same target restores the backup and exits nonzero; inspect the preserved `.staging` directory before retrying. Do not remove the backup before validating the new agent session. Actual process termination and filesystem races are not yet proven; these remain release blockers.
