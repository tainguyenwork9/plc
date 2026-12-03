# PLC uninstall (development build)

Preview with `python skills/project-lifecycle/scripts/plc.py uninstall --host codex --scope project --root . --dry-run`; then omit `--dry-run` to remove the managed PLC skill. `sh uninstall.sh` and `./uninstall.ps1` are wrappers where supported.

Uninstall checks every managed file hash and refuses deletion if a file changed or an unowned file appeared inside the PLC skill directory. It leaves sibling skills, upstream tools, Python and Git untouched. A prior `project-lifecycle.backup` from update remains for manual review. On conflict, inspect the destination and preserve your edits; this command has no force option.
