# F001 test strategy

Unit/CLI behavior: Python 3.11+ `unittest` against temporary project trees. Verify real filesystem effects, exit codes and negative inputs. Keep simulated write failure distinct from process interruption. Test version ordering, malformed inventories, path traversal, symlinks and Windows junctions without touching user paths.

Integration: first install, repeat, existing other skill, existing conflicting skill, update, backup, rollback and guarded uninstall. Host activation requires a fresh session for each claimed adapter and read-only skill invocation, recorded with actual version and revision. Executable presence is insufficient.

Platform: Windows, Linux and macOS must run the full suite and native wrapper syntax checks. CI matrix is configured but evidence is pending. Windows local suite currently has one SKIP for directory symlink creation. Security release gate requires an alternate real junction/symlink test or a tested platform where this case runs.

E2E: scaffold a greenfield project, adopt a brownfield project, create F001-style spec/plan/task/evidence, hand off, resume in a second supported host, verify gates. This has not run. No coverage percentage or production readiness is claimed.
