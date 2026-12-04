# Changelog

## 1.1.0 (unreleased, development)

- Began baseline and upstream audit with explicit compatibility and risk reports.
- Drafted F001 installer specification and task trace.
- Added Python-based managed install, dry-run, update backup and guarded uninstall for Codex/Claude skill directories, plus thin PowerShell/POSIX wrappers.
- Added behavior tests. Host activation, all-platform validation and release acceptance remain pending.
- Added pinned upstream source snapshot, read-only doctor/integrations/version commands, and a SHA-pinned three-OS × two-Python CI workflow with a pinned-tool dependency audit. Exact implementation commit `c338603` passed all six matrix jobs (53 tests each, zero skips) and the security job in [run 47235575612](https://github.com/tainguyenwork9/plc/actions/runs/47235575612). Native host activation and release acceptance remain pending.
- Stage and verify installation before promotion; detect a stale staging directory and restore an interrupted update's backup on the next update call.
- Add explicit interactive confirmation and per-file dry-run output for managed installation actions.

## 1.0.0

- Initial PLC master skill, playbooks, templates and scaffold checker.
