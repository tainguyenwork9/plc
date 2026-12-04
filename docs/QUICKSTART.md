# Quickstart (development build)

From a checkout, run `python skills/project-lifecycle/scripts/plc.py install --host codex --scope project --root <project-path> --dry-run`. Review the target, proposed file count, dependency summary and any ownership conflict, then repeat without `--dry-run`. For Claude Code use `--host claude`. PLC core has no external Python package dependencies; optional upstreams are installed separately. Run `python skills/project-lifecycle/scripts/plc.py doctor --host codex --scope project --root <project-path>`; `FILES_OK` checks copied PLC files, while upstream `NOT_VERIFIED` means no real agent smoke has been recorded.

For an initialized PLC project, run `python skills/project-lifecycle/scripts/plc.py status --root <project-path>` to read the profile, project state, gate verdicts and integration smoke status. This command does not modify project files.

PLC itself needs Python 3.11+ and the standard library only. Optional upstreams are installed separately and may need additional tools; for example, the pinned Graphify requires Python >=3.11.5,<3.15 and uv or pipx. Skip Graphify if your Python is outside that range.

Open a new agent session in the project and invoke `project-lifecycle` using that host's actual skill mechanism. For a new software project, request `init` mode and specify goals and profile; the Python `plc.py init --root <project-path>` creates only a minimal scaffold. The master skill routes to the relevant playbook. Install the five upstreams separately after reviewing pinned contracts in `references/upstreams.lock.json`; their availability is not implied by installing PLC.

Windows shell policy may block `.ps1`; use the Python command directly. This development build has only been exercised on Windows locally. CI runs on three OSes when the workflow executes on GitHub; CI configuration is not test evidence by itself.
