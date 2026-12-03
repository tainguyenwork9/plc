# Compatibility baseline

Labels: Native = activated and smoke tested; Adapter = PLC adapter exercised; Manual = documented manual procedure exercised; Untested = documented route without PLC smoke; Unsupported = explicit lack of mechanism. The current audit does not promote documentation to tested support.

| Host | Documented route / evidence | PLC v1.1 status |
|---|---|---|
| Claude Code | [Spec Kit installation](https://github.com/github/spec-kit/blob/2a559c5e4517902884f021ca1b0d2cbfd6226c09/docs/installation.md), [Superpowers README](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md) | Untested |
| Claude Desktop coding environment | Host capabilities depend on Code tab/plugin context; no PLC activation test | Untested |
| OpenAI Codex CLI | In a disposable Windows project, `codex exec --skip-git-repo-check -s read-only` discovered the installed PLC skill and used its `status`/default `Standard` guidance. Spec Kit project skills were also discoverable. | Native read-only smoke on Codex CLI/Windows; other workflows untested |
| OpenAI Codex App | Codex CLI evidence does not establish app discovery or activation of this project-installed PLC skill. | Untested |
| Antigravity | PLC README calls for discovery check; no run | Untested |
| OpenCode | [Ponytail INSTALL](https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/INSTALL.md) documents a route; no PLC run | Untested |
| GitHub Copilot | [Spec Kit installation](https://github.com/github/spec-kit/blob/2a559c5e4517902884f021ca1b0d2cbfd6226c09/docs/installation.md) documents integration; no PLC run | Untested |
| Cursor | [Ponytail INSTALL](https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/INSTALL.md) documents rule/hook paths; no PLC run | Untested |
| Generic Agent Skills host | Requires discovery and invocation proof per host | Untested |

| OS | Observed PLC test | Installer E2E | Status |
|---|---|---|---|
| Windows | Development suite 48/48, 0 SKIP on Python 3.11.18 and 3.15.2 locally; [GitHub Actions 3.11](https://github.com/tainguyenwork9/plc/actions/runs/47231688846/job/144700136622) and [3.13](https://github.com/tainguyenwork9/plc/actions/runs/47231688846/job/144700136355), both 48/48 PASS | CLI install/reinstall/update/uninstall tests in temp directory, interactive confirmation, real junction, edit during uninstall, killed update child with recovery, bounded diagnostics, malformed manifests, status state preservation, PowerShell and POSIX wrapper checks; CI lint/format, compile, manifest and repository validation | Platform matrix PASS on Python 3.11/3.13; local 3.15 PASS; Codex CLI read-only status smoke PASS; other host activations NOT_RUN |
| Linux | [Ubuntu 3.11](https://github.com/tainguyenwork9/plc/actions/runs/47231688846/job/144700136647) and [3.13](https://github.com/tainguyenwork9/plc/actions/runs/47231688846/job/144700136684), each 48/48 PASS, 0 SKIP | Installer CLI integration tests; shell syntax; lint/format, compile, manifest and repository checks | CI PASS; host activation NOT_RUN |
| macOS | [macOS 3.11](https://github.com/tainguyenwork9/plc/actions/runs/47231688846/job/144700136485) and [3.13](https://github.com/tainguyenwork9/plc/actions/runs/47231688846/job/144700136715), each 48/48 PASS, 0 SKIP | Installer CLI integration tests; shell syntax; lint/format, compile, manifest and repository checks | CI PASS; host activation NOT_RUN |

Host/OS support is not a claim about all five upstreams. Each integration needs a separate install, version, invocation and smoke record. Unslop can be NA for projects without UI.
