# PLC installation (development build)

PLC's installer requires Python 3.11+ and only the Python standard library; PLC install does not need uv or network access and does not require administrator rights. The PLC installer currently accepts `--host codex` (project `.agents/skills`, user `~/.agents/skills`) or `--host claude` (project `.claude/skills`, user `~/.claude/skills`). Antigravity, OpenCode and GitHub Copilot also document Agent Skills paths, but PLC has no installer aliases or activation smoke for them yet; see the [compatibility matrix](audit/COMPATIBILITY_MATRIX.md). Upstream dependencies have separate requirements: for example, the locked Graphify release requires Python >=3.11.5,<3.15 and uv or pipx. That restriction applies only if you choose to install Graphify.

```powershell
python skills/project-lifecycle/scripts/plc.py install --host codex --scope project --root . --dry-run
python skills/project-lifecycle/scripts/plc.py install --host codex --scope project --root .
```

On Linux/macOS, `sh install.sh --host codex --scope project --root . --dry-run` uses the same core. On Windows, `./install.ps1` is an optional wrapper if the local PowerShell policy permits scripts. Use the direct Python command when scripts are blocked; do not change global execution policy. `--scope user` targets the current user's home directory and requires explicit selection. Do not run a real user-scope installation until you have reviewed the destination.

An existing unowned `project-lifecycle` skill is preserved and install exits nonzero. Repeating the same install reports `ALREADY INSTALLED`. Installation copies PLC and its MIT LICENSE only. The five upstreams need separate review and installation through their official channels; see `docs/audit/UPSTREAM_CAPABILITIES.md`. File installation alone does not verify agent activation.

Graphify's project-scoped Codex installer, tested separately in a disposable Windows directory, writes `.codex/skills/graphify`, changes `AGENTS.md`, and adds `.codex/hooks.json`. Review these effects and hook trust before invoking it in an existing project; PLC never runs that command as part of its own install.

Add `--interactive` to preview the target and affected files, then require the exact answer `yes` before install/update/uninstall. Without that flag the CLI is non-interactive and never waits for input; `--dry-run` always remains read-only.

Update: `python skills/project-lifecycle/scripts/plc.py update --host codex --scope project --root . --dry-run`, then remove `--dry-run` after reviewing changes. A successful update keeps `project-lifecycle.backup`; inspect it before deleting it manually. The update command refuses a preexisting backup or modified managed files. This build does not yet provide full host activation checks or release-grade rollback validation.
