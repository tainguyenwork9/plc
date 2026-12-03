# PLC v1.0.0 baseline audit

Date: 2026-12-04. Baseline: `fce1269` (`main`, clean before audit). Scope: 36 tracked files: one master skill, 11 playbooks, 16 templates, one Python script, one test module, README and supporting notes. This is a source and test audit, not installation or host activation.

## Evidence

| Check | Command | Environment | Result |
|---|---|---|---|
| Git baseline | `git status --short --branch; git log --oneline --decorate -5; rg --files` | Windows PowerShell, `E:\project-lifecycle-v1.0.0` | Clean `main`, one root commit `fce1269`; exit 0 |
| Baseline suite | `python -m unittest discover -s tests -v` | Windows, local `python`; subsequent `python --version` returned 3.15.2 | 10 tests, 0 failures, exit 0, 2.900s |
| Source review | Read README, THIRD_PARTY, VALIDATION, master skill, all references/templates, `plc.py`, test module | Same | Completed; no runtime installation performed |

## Findings

| ID | Severity | Finding | Evidence / impact |
|---|---|---|
| BA-01 | Critical for v1.1 release | No installer, update, uninstall, dependency lock or host smoke workflow exists. | `rg --files`; only `plc.py init/check`. v1.1 acceptance cannot pass. |
| BA-02 | High | `safe_path` resolves paths before writes but `write_new` creates parents separately; concurrent symlink swaps and partial init are not transactional. | `skills/project-lifecycle/scripts/plc.py`; no rollback test. |
| BA-03 | High | Native integration status is self-reported JSON. A fabricated version/invocation/smoke `PASS` can satisfy `check`. | `check()` only validates fields, no actual invocation. |
| BA-04 | High | No Windows/Linux/macOS or agent activation E2E evidence. | Tests only spawn `plc.py` in temporary directories. |
| BA-05 | Medium | `VALIDATION.md` reports only 4 tests before timeout, now stale. | Fresh run above passed 10. Update after implementation with exact environment. |
| BA-06 | Medium | `init` can leave partial scaffold on write failure; repeated init preserves existing files but does not validate their content. | `write_new` loop and `test_non_overwrite`. |
| BA-07 | Medium | `check` accepts any existing local evidence file and syntactically valid commit; it does not verify provenance or approval. | `test_pass_metadata` writes `example` evidence. This is intentionally structural, but must not be marketed as a quality gate. |
| BA-08 | Low | Templates are deliberately placeholders; creating all on init would produce noise. | Current init writes only project brief, status and handoff. Retain selective creation. |
| BA-09 | High | Local Python 3.15.2 is beyond Graphify's documented `<3.15` range. | Graphify must use a compatible isolated runtime; do not claim local integration is available. |

## Test quality

The ten tests assert real CLI exit codes and filesystem effects, so they are useful structural tests rather than pure mocks. They omit failure halfway through init, symlink/junction races, malformed manifests beyond JSON syntax, reinstall of conflicting skill, update/uninstall, dependency detection, and host activation. The `test_pass_metadata` name is narrow: it checks accepted metadata syntax, not a genuine review. No coverage measurement was run. Windows shell invocation is observed; Linux/macOS are NOT_RUN.

## Gate

G0 discovery: evidence collected, but no owner approval recorded. G1–G8: NOT_RUN for v1.1. Phase 0 documents are analysis and do not grant Development Readiness. The next milestone is a reviewed feature spec and design; no product code has changed in this phase.
