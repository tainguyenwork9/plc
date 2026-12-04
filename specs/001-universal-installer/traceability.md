# F001 traceability — current development state

Baseline: v1.0 root commit `fce1269`. Implementation test evidence below is tied to exact code commit `c338603` and CI run `47235575612`; later commits record documentation and audit evidence. Evidence summary is in [evidence](evidence/README.md) and detailed command outcomes in [verification report](../../VERIFICATION_REPORT.md). A PASS below means only the stated local behavior; it is not full AC acceptance across OSes/hosts.

| Requirement / AC | Task | Implementation | Evidence / current verdict |
|---|---|---|---|
| FR-001 / AC-001 | T-006 | PowerShell/POSIX wrappers call Python core | Windows PowerShell (process-local policy bypass) and Git Bash wrapper runtime both invoked the same core; invalid-host exit 1 matched and dry-run exit 0 left isolated root empty (VR-034). Default PowerShell policy blocks direct launch. Linux/macOS runtime/exit-code propagation NOT_RUN. Partial. |
| FR-002 / AC-002 | T-002 | `installer.destination` | Unknown host and missing project root reject without writes. Windows local tests PASS. |
| FR-003 / AC-003 | T-003 | install/update/uninstall dry-run | Preview lists proposed PLC files/actions, states external Python dependencies are none for install/update/uninstall, and reports ownership or backup conflicts without writing. All install/update/uninstall dependency and conflict-preview behavior passed exact-commit CI run [47235575612](https://github.com/tainguyenwork9/plc/actions/runs/47235575612) at `c338603` (53 tests/job). Optional upstream installers remain separate; full upstream dependency resolution is outside the PLC core. |
| FR-004 / AC-004 | T-002 | managed inventory and conflict refusal | Existing unowned skill remains byte-identical. PASS on Windows. |
| FR-005 / AC-005 | T-003 | idempotent install | Repeat install and unrelated sibling preservation tested. PASS on Windows and separate Codex project smoke. |
| FR-006 / AC-006 | T-003 | staging, promotion, recovery | Injected failure and actual child kill after backup rename/before promotion; next update restores backup. Other kill points/OSes NOT_RUN. Partial. |
| FR-007 / AC-007 | T-004 | backup, downgrade guard, update | Downgrade, unmanaged file, promotion failure and backup preservation tested on Windows. Full crash matrix NOT_RUN. Partial. |
| FR-008 / AC-008 | T-004 | owned hash/tree checks before deletion | Edited managed file, added file/dir, traversal and Windows junction refusal tested. Races and other OSes NOT_RUN. Partial. |
| FR-009 / AC-009 | T-001/T-005 | immutable lock, capabilities, reasons, doctor/integrations | Five pinned source/license/install/verify contracts and fallbacks validated. Spec Kit and Graphify source installs probed in isolated Windows uv dirs. Other three host activations NOT_RUN. Partial. |
| FR-010 / AC-010 | T-005 | doctor and bounded CLI probes | Missing PLC, invalid tree, missing/failing/versioned CLI and malformed JSON paths tested. CLI invocation does not prove source provenance or host smoke. Windows PASS for covered cases. |
| FR-011 / AC-011 | T-006 | legacy init/check retained | Baseline 10-test suite recorded; current project structural tests PASS on Windows. Migration beyond current schema has not been exercised. Partial. |
| FR-012 / AC-012 | T-006 | interactive preview/explicit yes; non-interactive CLI | Decline/accept install and dry-run behavior tested. Interactive update/uninstall approval paths not independently tested. Partial. |
| NFR-001 | T-006/T-007 | no elevation/global policy mutation in core | Source review; Windows runtime evidence only. Linux/macOS NOT_RUN. Partial. |
| NFR-002 | T-002/T-007 | canonical path, link and tree checks | Traversal and junction tests PASS on Windows. Concurrent replacement races and Linux/macOS NOT_RUN. Partial. |
| NFR-003 | T-001/T-007 | installer has no remote download/execute path | Source review and pinned lock; local and CI pip-audit found no known issues in pinned scanner/CI tool dependency trees (VR-023/025). PLC source, upstream repositories and host plugins remain outside the package scan. Partial. |
| NFR-004 | T-007 | no credential handling in installer | Targeted heuristic credential-pattern scan of 93 tracked text files found no matches (VR-032). No dedicated secret fixture/leakage test or complete secret scan; partial, NOT_ACCEPTED. |
| NFR-005 | T-008 | master skill routes to canonical spec/task and selected playbooks | Codex CLI read-only status smoke; manual review limited. Full multi-host review pending. Partial. |
| F001-FR-013 / F001-AC-013 | T-009 | `skills/project-lifecycle/scripts/plc.py status` reads `.plc/state.json` and `.plc/integrations.json`; two unit tests cover summary, no state-file mutation and missing-state error | VR-018; local Windows temp-project test only. PASS for stated local behavior; cross-host CLI exposure NOT_RUN. |

## Coverage limits

Current local Windows suite: 53 tests, zero skips on Python 3.11.18 and 3.15.2. GitHub Actions run 47235575612 at `c338603` passed 53 tests/job with zero skips on Windows, Ubuntu and macOS for Python 3.11 and 3.13; Ruff, format, compile, manifest and repository checks also passed in CI. The expanded pip-audit job passed with no known vulnerabilities in the pinned scanner/CI-tool tree. Actions are SHA-pinned and token permissions are read-only. Independent review, broader source/upstream security review, full host activation and release-artifact checks remain NOT_RUN. F001 AC/NFR are not collectively accepted; G5 remains NOT_RUN and release remains NOT READY.
