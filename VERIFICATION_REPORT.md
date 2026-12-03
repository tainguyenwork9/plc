# Verification report — v1.1.0 development snapshot

Verdict: NOT READY. Tested baseline: local `16a8ecf` plus installer race-safety changes in the working tree. Environment: Windows, Python 3.11.18 and 3.15.2. Independent review: NOT_RUN.

| Test ID | Command / check | Exit | Result | Limit |
|---|---|---:|---|---|
| VR-001 | `python3.11 -m unittest discover -s tests -q` | 0 | 36 tests, 0 fail, 0 SKIP (13.125s) | Interactive confirmation, dry-run file listing, junction, edit between verification and uninstall, and actual child-process kill during update; local Windows only. |
| VR-007 | `python -m unittest discover -s tests -q` (Python 3.15.2) | 0 | 36 tests, 0 fail, 0 SKIP (9.517s) | Local Windows only. |
| VR-002 | `powershell -NoProfile -ExecutionPolicy Bypass -File ./install.ps1 --host codex --scope project --dry-run --root .` | 0 | Dry-run displayed target and file count | Process-local policy bypass; no real host activation. |
| VR-003 | Git for Windows `sh -n install.sh uninstall.sh` and `sh install.sh --host codex --scope project --root . --dry-run` | 0 | Syntax and dry-run passed | Not a Linux/macOS test. |
| VR-004 | PowerShell parser of `install.ps1`, `uninstall.ps1` | 0 | Syntax passed | Does not prove all runtime branches. |
| VR-005 | `graphify --version`; `Get-Command graphify`; `uv tool list` | 1 / 0 / 0 | `graphify.exe` exists at `C:\Users\ntai\.local\bin`, but launch fails with `uv trampoline failed to canonicalize script path`; uv reports `No tools installed`. | The executable appears to be an orphaned uv launcher; this inference does not prove Graphify itself is broken. No repair or reinstall was attempted. |
| VR-006 | `wsl --list --quiet` | 1 | WSL not installed | Linux local test unavailable. |
| VR-008 | Isolated `uv tool install graphifyy --from git+https://github.com/Graphify-Labs/graphify.git@32836e2b92d7e5e65f709f6d920e4c13af5e59f6 --python 3.11`; isolated `graphify --version` and `install --project --platform codex` in a disposable directory | 0 | Installed `graphifyy==0.9.126`; CLI reported `graphify 0.9.126`; project install created `.codex/skills/graphify`, `AGENTS.md` and `.codex/hooks.json`. | Windows only; no Codex session activation, hook trust or graph build/query smoke. User's default uv tool directory was not changed. |

The child-process test kills update after the old tree is renamed to `.backup` and before promotion; a subsequent update restores that tree and preserves `.staging` for inspection. It does not cover every interruption point or concurrent filesystem mutation. Requirement mapping is in [F001 traceability](specs/001-universal-installer/traceability.md). CI workflow has not executed; macOS/Linux and all native agent smoke checks are NOT_RUN. No release artifact or checksum exists. Test command output was observed in this session, but raw logs have not yet been saved as immutable artifacts.
