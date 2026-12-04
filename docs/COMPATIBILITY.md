# Compatibility

The evidence-based host and OS matrix is in [audit/COMPATIBILITY_MATRIX.md](audit/COMPATIBILITY_MATRIX.md). PLC installer aliases currently cover Codex and Claude Code. Official documentation also defines Agent Skills discovery paths for Antigravity, OpenCode and GitHub Copilot, but PLC has no installer aliases or activation evidence for those hosts. Cursor documents Agent Skills support, but its current filesystem route was not verified in this audit.

A read-only status-mode smoke passed for the project-installed PLC skill in Codex CLI on Windows. Codex App, Claude Code, Antigravity, OpenCode, Copilot and Cursor invocation remain untested. Local Windows suites pass 53 tests on Python 3.11.18 and 3.15.2. GitHub Actions run [47235575612](https://github.com/tainguyenwork9/plc/actions/runs/47235575612) passed the implementation on Windows, Linux and macOS for Python 3.11 and 3.13 plus the security job. CI verifies the CLI/workflow, not native host activation.
