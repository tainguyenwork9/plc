# F001 research and decisions to verify

- Current `plc.py` uses only Python standard library and provides `init/check`; retain these entrypoints for backward compatibility. Its `safe_path` resolves symlinks but transaction and race protections are absent (`docs/audit/BASELINE_AUDIT.md`).
- Source snapshots and installation routes: `docs/audit/UPSTREAM_CAPABILITIES.md`. These are documentation observations, not smoke tests or release pins.
- Preferred approach: Python core plus thin PowerShell/POSIX launchers. It reuses existing code, minimizes divergence and supports three OSes with one testable implementation. Alternative: separate shell installers avoids Python bootstrap but duplicates transaction/security logic; rejected for this feature. Alternative: package-manager plugin engine increases scope and conflicts with independent upstream ownership.
- Python requirement for PLC installer is still a design decision. Python 3.11+ is documented by v1.0 script and Spec Kit; Graphify requires 3.11.5+ when installed. Missing Python should yield guidance, not silent install.
- Spec Kit and Superpowers were not invoked as installed PLC project integrations. This feature's spec and plan use equivalent manual Markdown workflow. Superpowers process skills were read in the current Codex environment; that is not proof of project activation.
