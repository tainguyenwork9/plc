# F001 test strategy

Unit/CLI behavior: Python 3.11+ `unittest` against temporary project trees. Verify real filesystem effects, exit codes and negative inputs. Keep simulated write failure distinct from process interruption. Test version ordering, malformed inventories, path traversal, symlinks and Windows junctions without touching user paths.

Integration: first install, repeat, existing other skill, existing conflicting skill, update, backup, rollback and guarded uninstall. Host activation requires a fresh session for each claimed adapter and read-only skill invocation, recorded with actual version and revision. Executable presence is insufficient.

Platform: Windows, Linux and macOS run the full suite in CI; run [47235575612](https://github.com/tainguyenwork9/plc/actions/runs/47235575612) passed all six OS/Python jobs, 53 tests/job. CI checks POSIX shell and PowerShell syntax. Native wrapper runtime is not proven on every OS. Windows local suite uses a real junction when ordinary symlink creation is unavailable and currently has no SKIP. Filesystem races and abrupt termination still need separate verification.

E2E: scaffold a greenfield project, adopt a brownfield project, create F001-style spec/plan/task/evidence, hand off, resume in a second supported host, verify gates. This has not run. No coverage percentage or production readiness is claimed.
