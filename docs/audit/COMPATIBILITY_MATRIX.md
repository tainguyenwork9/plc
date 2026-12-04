# Compatibility baseline

Labels: Native = activated and smoke tested; Adapter = PLC adapter exercised; Manual = documented manual procedure exercised; Untested = documented route without PLC smoke; Unsupported = explicit lack of mechanism. Documentation routes checked against official host docs on 2026-12-04; this does not promote path discovery to PLC activation support.

| Host | Documented route / evidence | PLC v1.1 status |
|---|---|---|
| Claude Code | [Skills docs](https://code.claude.com/docs/en/skills): project `.claude/skills/`, user `~/.claude/skills/`; folders contain `SKILL.md`. | PLC path adapter exists; Codex CLI smoke does not establish Claude activation; NOT_RUN |
| Claude Desktop coding environment | Host capabilities depend on Code tab/plugin context; no PLC activation test | Untested |
| OpenAI Codex CLI | [Agent Skills docs](https://developers.openai.com/api/docs/guides/tools-skills) and PLC installer map project `.agents/skills/`, user `~/.agents/skills/`. In a disposable Windows project, `codex exec --skip-git-repo-check -s read-only` discovered PLC and used its `status`/default `Standard` guidance. | PLC path adapter and native read-only smoke PASS on Codex CLI/Windows; other workflows untested |
| OpenAI Codex App | Codex CLI evidence does not establish app discovery or activation of this project-installed PLC skill. | Untested |
| Antigravity | [Official Agent Skills docs](https://antigravity.google/docs/skills): App, CLI and IDE use project `.agents/skills/`; user scope is `~/.gemini/config/skills/`. PLC has no `antigravity` installer alias; no PLC invocation smoke. | Path contract documented; PLC adapter and activation NOT_RUN |
| OpenCode | [Official skills docs](https://opencode.ai/docs/skills): project `.agents/skills/` compatibility path and user `~/.agents/skills/`; no PLC run. | Path contract documented; PLC adapter and activation NOT_RUN |
| GitHub Copilot | [Official skills docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills): project `.agents/skills/`, personal `~/.agents/skills/`; supported surfaces include Copilot CLI, app, cloud agent, code review and VS Code agent mode. No PLC run. | Path/surface contract documented; PLC adapter and activation NOT_RUN |
| Cursor | [Official 2.4 changelog](https://cursor.com/changelog/2-4) confirms Agent Skills support in editor and CLI; current official path documentation was not confirmed during this audit. No PLC run. | Exact path, PLC adapter and activation NOT_RUN |
| Generic Agent Skills host | The [Agent Skills standard](https://agentskills.io/) defines the skill package, not a universal host path. Each host needs its own discovery contract and invocation smoke. | Untested per host |

| OS | Observed PLC test | Installer E2E | Status |
|---|---|---|---|
| Windows | Development suite 53/53, 0 SKIP on Python 3.11.18 and 3.15.2 locally; GitHub matrix at c338603 ran 53/53 on Python 3.11/3.13 | CLI install/reinstall/update/uninstall tests in temp directory, interactive confirmation, real junction, edit during uninstall, killed update child with recovery, bounded diagnostics, malformed manifests, status state preservation, install/update/uninstall dry-run dependency/conflict reporting; PowerShell and POSIX wrapper checks | Local and exact-commit CI PASS; Codex CLI read-only status smoke PASS; other host activations NOT_RUN |
| Linux | [Ubuntu 3.11](https://github.com/tainguyenwork9/plc/actions/runs/47235575612/job/144713662078) and [3.13](https://github.com/tainguyenwork9/plc/actions/runs/47235575612/job/144713662231), each 53/53 PASS, 0 SKIP | Installer CLI integration tests; shell syntax; lint/format, compile, manifest and repository checks | 53/53 exact-commit CI PASS; host activation NOT_RUN |
| macOS | [macOS 3.11](https://github.com/tainguyenwork9/plc/actions/runs/47235575612/job/144713662186) and [3.13](https://github.com/tainguyenwork9/plc/actions/runs/47235575612/job/144713662110), each 53/53 PASS, 0 SKIP | Installer CLI integration tests; shell syntax; lint/format, compile, manifest and repository checks | 53/53 exact-commit CI PASS; host activation NOT_RUN |

Host/OS support is not a claim about all five upstreams. Each integration needs a separate install, version, invocation and smoke record. Unslop can be NA for projects without UI.
