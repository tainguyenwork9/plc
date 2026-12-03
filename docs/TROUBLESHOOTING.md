# Troubleshooting

- `Unsupported host`: this build has no validated path adapter for that host. Use the host's manual skill instructions after reviewing its documentation.
- `Not a managed installation`: an existing skill has no PLC inventory; preserve it and inspect before choosing a different target.
- `Modified managed file`: local edits differ from the installation inventory. Back up and review them before update/uninstall.
- `Backup already exists`: review the previous `project-lifecycle.backup`; update will not overwrite it.
- PowerShell script blocked: use `python skills/project-lifecycle/scripts/plc.py ...` directly; do not change machine-wide execution policy.
- Upstream says `NOT_VERIFIED`: executable discovery or file presence is insufficient. Activate and invoke the skill in a real host session and record the result.
