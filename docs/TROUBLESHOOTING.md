# Troubleshooting

- `Unsupported host`: this build has no validated path adapter for that host. Use the host's manual skill instructions after reviewing its documentation.
- `Not a managed installation`: an existing skill has no PLC inventory; preserve it and inspect before choosing a different target.
- `Modified managed file`: local edits differ from the installation inventory. Back up and review them before update/uninstall.
- `Backup already exists`: review the previous `project-lifecycle.backup`; update will not overwrite it.
- `Staging directory already exists`: a prior operation may have been interrupted. Preserve and inspect `project-lifecycle.staging`; do not delete it blindly. If the active skill is absent and a verified backup exists, `update` restores the prior version and exits nonzero.
- PowerShell script blocked: use `python skills/project-lifecycle/scripts/plc.py ...` directly; do not change machine-wide execution policy.
- Upstream says `NOT_VERIFIED`: `plc doctor` probes `specify version` and `graphify --version` with a five-second timeout. A working CLI proves invocation only, not its source revision or host activation. `cli=FAILED` or `TIMED_OUT` makes doctor exit nonzero; inspect the executable and install from the reviewed source. Skill/plugin-only upstreams require a real host session and recorded invocation.
