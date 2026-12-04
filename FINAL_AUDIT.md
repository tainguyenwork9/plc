# Final audit — PLC v1.1.0 development snapshot

## Verdict

**DEV-ONLY / NOT READY.** This is the required final-audit artifact for the current development snapshot, not an acceptance or release approval. No v1.1.0 tag, release artifact or publication exists. G3 owner approval is pending; G5/G6 and F001 acceptance are not complete. See [release readiness](RELEASE_READINESS.md), [acceptance](specs/001-universal-installer/checklists/acceptance.md) and [handoff](HANDOFF.md).

## Completed work and important decisions

- Added a standard-library Python installer core, PowerShell/POSIX wrappers, managed install/update/uninstall, dry-run previews, ownership checks, guarded rollback, doctor/integrations and read-only status CLI. Detailed implementation and requirement mapping: [F001 traceability](specs/001-universal-installer/traceability.md).
- PLC installs its own skill only; the five upstreams remain independently installed and updated from reviewed pins. This boundary is documented in ADR-001 as **proposed** and still needs owner approval at G3. PLC must not imply that installing a file activates a host.
- The owner selected MIT for PLC; [LICENSE](LICENSE) is present and copied into the skill package. Upstream license and attribution notes are in [THIRD_PARTY](THIRD_PARTY.md) and [upstream audit](docs/audit/UPSTREAM_CAPABILITIES.md).
- Audit and implementation scopes, known limits, test outcomes and raw logs are linked in the [verification report](VERIFICATION_REPORT.md) and [evidence index](specs/001-universal-installer/evidence/README.md).

## Upstream status

| Upstream | Pin / evidence | Current status |
|---|---|---|
| Spec Kit | `2a559c5e4517902884f021ca1b0d2cbfd6226c09`; isolated Windows CLI install/init probe passed (VR-010). | Docs and CLI behavior inspected; no live host activation. |
| Superpowers | `22f0b463e7a5e579904dd6211a520321035526f7`. | Source docs/license inspected; no isolated installation or host activation smoke. |
| Graphify | `32836e2b92d7e5e65f709f6d920e4c13af5e59f6`; isolated Windows CLI/version and project-file setup passed (VR-008/011). | Live agent invocation, hook trust and graph workflow remain unverified. |
| Unslop | `620163eedb3529d9cd23a3994ed8d287d06f760d`. | Source docs/license inspected; UI-only; activation not run. |
| Ponytail | `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`. | Source docs/license inspected; hooks/permissions require separate review; activation not run. |

All exact pins, licenses, official install/verify routes, capabilities and fallbacks: [immutable lock](skills/project-lifecycle/references/upstreams.lock.json) and [source audit](docs/audit/UPSTREAM_CAPABILITIES.md). None of these statuses means native activation PASS.

## Host and operating-system status

| Surface | Evidence-based status |
|---|---|
| Codex CLI | Windows read-only PLC `status` smoke passed (VR-013). Other workflows and Codex App activation untested. |
| Claude Code | Official path documented; CLI absent from this Windows PATH; activation NOT_RUN. |
| Antigravity, OpenCode, GitHub Copilot | Official Agent Skills paths documented, but PLC installer aliases/adapters and activation smoke are missing. Treat as unsupported by the PLC installer in this build. |
| Cursor, Claude Desktop | Current exact path/coding surface not sufficiently verified for PLC activation; untested. |
| Windows | 53/53 tests, zero skips locally on Python 3.11.18 and 3.15.2; wrappers and adversarial filesystem cases partly exercised. See VR-001–VR-007 and VR-026–VR-033. |
| Linux and macOS | Exact implementation commit `c338603` passed 53 tests with zero skips on Python 3.11 and 3.13 in GitHub Actions (VR-029). This verifies CI test/runtime coverage, not every wrapper path or native host activation. |

Detailed routes, shell scopes and limitations: [compatibility matrix](docs/audit/COMPATIBILITY_MATRIX.md). Wrapper runtime exit-code propagation has not been separately proven on every OS; syntax checks alone do not satisfy AC-001.

## Remaining issues and technical debt

- **G3 owner decision:** approve or reject architecture boundary and host scope; do not infer approval from MIT selection or prior implementation. G3 remains BLOCKED in [readiness checklist](specs/001-universal-installer/checklists/readiness.md).
- **Process deviation:** implementation tasks are recorded as done even though G3 owner approval is still missing and the implementation plan says not to start T-001 before G3. This work must not be treated as G3-authorized or release-accepted retroactively. The owner needs to review the actual boundary/behavior and decide whether to accept the existing work, require changes, or reset scope before further implementation proceeds.
- **Host adapters:** choose whether Antigravity/OpenCode/Copilot adapters are in v1.1.0; if yes, implement and test project/user targets, then perform native host smoke. The current installer only aliases Codex and Claude Code.
- **Safety verification:** complete update/uninstall process-interruption matrix, concurrent filesystem race coverage and broader adversarial path review. One killed update process and selected path cases do not prove all recovery points.
- **Confirmed malformed-state defect (VR-035):** a JSON array in `.plc-install.json` causes `doctor`, `update` and `uninstall` to leak an `AttributeError` traceback instead of a controlled diagnostic. Fix input validation and add regression coverage after the G3 authorization decision; AC-010 remains open.
- **Security:** pinned-tool dependency audit found no known vulnerabilities, and VR-032 heuristic scan found no credential-pattern matches in tracked text files. PLC source/upstream security review, complete secret fixture/leak scan, binary/untracked coverage and external-link checks remain incomplete.
- **Verification/release:** independent full review, acceptance closure, clean artifact build/install/upgrade smoke, checksum and G5/G6 approval remain open. No release package exists.
- Risk register and severity details: [RISK_REGISTER.md](docs/audit/RISK_REGISTER.md). Remaining known constraints include Windows PowerShell policy, upstream host semantics, path races and evidence bounded to tested environments.

## Install and use the development build

Requirements and safe commands are in [installation](docs/INSTALLATION.md) and [quickstart](docs/QUICKSTART.md). The installer currently supports `--host codex` and `--host claude`; preview first with `--dry-run`, and review the destination before a real install. PLC does not install upstreams. For lifecycle use, invoke `project-lifecycle` in a supported host and select a mode (`init`, `adopt`, `spec`, `plan`, `design`, `build`, `audit`, `fix`, `change`, `release`, `maintain`, `handoff`, `resume`, or `status`) and profile (`Lite`, `Standard`, `Production`). A minimal CLI scaffold is documented in Quickstart. File copying alone is not host activation.

## Roadmap before any v1.1.0 release

1. Obtain the owner’s G3 architecture/host-scope decision and assess already-completed work against it.
2. Close selected host adapters and per-host activation smoke; run wrapper exit-code tests on Windows, Linux and macOS.
3. Complete crash/race and broader source/upstream security checks; close traceability and task acceptance only with matching evidence.
4. Obtain independent G5 review; build a clean versioned artifact, test install/upgrade/uninstall on a clean environment, calculate/verify checksum, then obtain G6 owner approval.
5. Only after all gates pass, prepare release notes and consider an authorized tag/publication. No roadmap item grants release authorization.

Post-v1.1 roadmap candidates: expand verified host coverage, broaden platform fault injection, and improve artifact-level provenance/security checks. Do not promise these as implemented.
