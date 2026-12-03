# Changelog

## 1.1.0 (unreleased, development)

- Began baseline and upstream audit with explicit compatibility and risk reports.
- Drafted F001 installer specification and task trace.
- Added Python-based managed install, dry-run, update backup and guarded uninstall for Codex/Claude skill directories, plus thin PowerShell/POSIX wrappers.
- Added behavior tests. Host activation, all-platform validation and release acceptance remain pending.
- Added pinned upstream source snapshot, read-only doctor/integrations/version commands, and a three-OS CI workflow (not yet observed running).
- Stage and verify installation before promotion; detect a stale staging directory and restore an interrupted update's backup on the next update call.
- Add explicit interactive confirmation and per-file dry-run output for managed installation actions.

## 1.0.0

- Initial PLC master skill, playbooks, templates and scaffold checker.
