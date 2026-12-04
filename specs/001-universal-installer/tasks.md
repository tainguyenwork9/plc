# F001 canonical task list

This file remains the single backlog. Status reflects current local implementation and evidence, not release acceptance. Completed development tasks still have cross-platform or release gaps recorded below.

- [x] F001-T-001 Manifest and immutable integration contracts — FR-009. Lock pins five revisions and records capabilities, license, install/verify route, host scope, reason, fallback and update policy. Source metadata/docs audited; only Spec Kit and Graphify CLI installs probed.
- [x] F001-T-002 Secure target mapping and managed inventory — FR-002/004. Codex and Claude skill targets; conflict refusal, hashes, traversal/link checks. Windows tests pass.
- [x] F001-T-003 Transactional install, dry-run and repeat install — FR-003/005/006. Staging/promotion, no-write preview with explicit no-external-dependency summary and conflict report, recovery after injected failure and one actual child-process kill on Windows.
- [x] F001-T-004 Update and uninstall with preservation — FR-007/008. Backup, downgrade refusal, unmanaged/edited tree refusal, scoped deletion. Windows tests pass.
- [x] F001-T-005 Doctor and upstream contracts — FR-009/010. Bounded CLI invocation/version probes, invalid tree/manifests and explicit NOT_VERIFIED reasons. Does not verify source provenance or host activation.
- [x] F001-T-006 Windows wrappers and v1.0 compatibility — FR-001/011/012. Python CLI and PowerShell/POSIX wrappers exist; Windows runtime checks pass. CI validates POSIX shell and PowerShell syntax, but does not prove real wrapper invocation on every OS.
- [x] F001-T-009 Read-only status CLI — FR-013. Reports profile, project state, gate verdicts and integration smoke markers; success and missing-state behavior tested on Windows without state mutation.
- [ ] F001-T-007 Cross-platform CI, security and host smoke — all NFR. GitHub Actions run [47235575612](https://github.com/tainguyenwork9/plc/actions/runs/47235575612) at `c338603` passed all six Windows/Linux/macOS × Python 3.11/3.13 jobs (53 tests/job) plus security; actions are SHA-pinned and token permissions read-only. Broader source/upstream security review, remaining interruption/race matrix and native host smoke remain open.
- [ ] F001-T-008 User docs, migration, trace and release verification — all FR. Docs and trace updated; owner selected MIT. Independent review, release artifact/checksum, full acceptance and G3/G5/G6 remain open.

Never mark tasks complete from file presence alone. See [traceability](traceability.md) and [evidence](evidence/README.md).
