# F001 test strategy and current evidence

## Required layers

- Unit: lock/schema validation, CLI version probes, path mapping, inventory hashes, malformed state, gate validation.
- Integration: fresh install, repeat install, collision preservation, dry-run, update, downgrade refusal, interrupted promotion recovery, uninstall preservation.
- Security: traversal, links/junctions, malformed manifests, command execution boundaries, secrets, unowned config and dependency scan.
- Platform: Windows, Linux and macOS, using each platform's real filesystem and shell.
- Host smoke: invoke installed project skill in a fresh session; distinguish Codex CLI from Codex App and other hosts.

## Evidence achieved

- Windows Python 3.11.18 and 3.15.2: 53 tests, zero failures/skips (see verification report for exact runs).
- GitHub Actions run 47235575612: current implementation, 53 tests per Windows, Ubuntu and macOS × Python 3.11 and 3.13 job; security job passed. All current behavior, including update/uninstall dependency and backup-conflict previews, passed exact-commit run 47235575612 at `c338603`; see `VERIFICATION_REPORT.md`.
- Actual child process killed during update at backup/promotion boundary; recovery checked.
- Windows junction, traversal, modified/unmanaged file refusal and manifest shape checks.
- Spec Kit and Graphify installed from locked source commits into isolated uv tool directories; PLC skill co-existence checked.
- One read-only PLC status-mode Codex CLI smoke.
- Windows PowerShell and Git Bash install wrappers invoked the shared core: exit code 1 propagated for unsupported host, and dry-run exit 0 created no project files (VR-034). Linux/macOS wrapper runtime remains NOT_RUN.
- Windows PowerShell and Git Bash uninstall wrappers invoked the same core; valid dry-run preserved the installed tree, and invalid-host errors returned exit 1 (VR-036). Linux/macOS runtime remains NOT_RUN.
- Ruff 0.14.6 lint/format and repository Markdown/template/lock checks pass locally.

## Not yet evidenced

- Direct interactive Linux/macOS workstation runs. GitHub Actions currently provides cross-platform CI evidence (Windows, Ubuntu and macOS × Python 3.11/3.13), but that does not prove native host activation or every environment-specific wrapper path.
- Every update/uninstall kill point and concurrent filesystem race.
- Broader PLC source/upstream security review and complete secret fixture scan. A targeted heuristic credential-pattern scan of 93 tracked text files found no matches (VR-032); it does not scan entropy, binary, untracked or ignored files. The pinned-tool dependency audit does not cover PLC source or separately installed upstreams; external URL/link validation is also NOT_RUN.
- Native activation for Spec Kit, Superpowers, Graphify, Unslop and Ponytail across supported hosts.
- Codex App, Claude Code, and project handoff/resume across hosts.
- Independent review and release artifact install/upgrade/checksum.

Do not treat the achieved Windows checks as satisfying these missing scopes. Release remains NOT READY.
