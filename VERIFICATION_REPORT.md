# Verification report — v1.1.0 development snapshot

Verdict: NOT READY. Tested baseline: local `a70cc9f` plus staged-transaction code/test changes in the working tree; documentation changes are uncommitted at the time of this report. Environment: Windows, Python 3.11.18 and 3.15.2. Independent review: NOT_RUN.

| Test ID | Command / check | Exit | Result | Limit |
|---|---|---:|---|---|
| VR-001 | `python3.11 -m unittest discover -s tests -v` | 0 | 31 tests, 0 fail, 0 SKIP (10.542s) | Real Windows junction and simulated interruption state; local Windows only. |
| VR-007 | `python -m unittest discover -s tests -v` (Python 3.15.2) | 0 | 31 tests, 0 fail, 0 SKIP (7.557s) | Local Windows only. |
| VR-002 | `powershell -NoProfile -ExecutionPolicy Bypass -File ./install.ps1 --host codex --scope project --dry-run --root .` | 0 | Dry-run displayed target and file count | Process-local policy bypass; no real host activation. |
| VR-003 | Git for Windows `sh -n install.sh uninstall.sh` and `sh install.sh --host codex --scope project --root . --dry-run` | 0 | Syntax and dry-run passed | Not a Linux/macOS test. |
| VR-004 | PowerShell parser of `install.ps1`, `uninstall.ps1` | 0 | Syntax passed | Does not prove all runtime branches. |
| VR-005 | `graphify --version` | 1 | `uv trampoline failed to canonicalize script path` | Upstream integration broken locally. |
| VR-006 | `wsl --list --quiet` | 1 | WSL not installed | Linux local test unavailable. |

Requirement mapping is in [F001 traceability](specs/001-universal-installer/traceability.md). CI workflow has not executed; macOS/Linux and all native agent smoke checks are NOT_RUN. No release artifact or checksum exists. Test command output was observed in this session, but raw logs have not yet been saved as immutable artifacts.
