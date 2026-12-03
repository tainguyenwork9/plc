# F001 — Universal installer (draft)

Canonical feature specification. Baseline: `fce1269`; audit: `docs/audit/`. Owner approval and G3 pending.

## Scope

Install, inspect, update and uninstall PLC skill files for a selected host and user/project scope on Windows, Linux and macOS. Upstream tools remain independently installed by their official methods; PLC records their integration contracts and gives pinned, reviewable instructions. No automatic plugin hook trust, execution-policy change, administrator requirement, or remote script execution.

| ID | Requirement | Acceptance |
|---|---|---|
| F001-FR-001 | Provide PowerShell and POSIX shell entrypoints over one Python standard-library core. | F001-AC-001: On each tested OS, wrapper launches the same versioned core and preserves its exit code. |
| F001-FR-002 | Resolve host and user/project destination only for supported, documented mappings. | F001-AC-002: Unknown or ambiguous host returns actionable error without writing. |
| F001-FR-003 | Dry-run reports exact proposed files, conflicts, dependencies and actions without writes. | F001-AC-003: Tree hashes before/after dry-run match. |
| F001-FR-004 | Install only PLC-owned files and preserve existing user files. | F001-AC-004: Existing conflicting skill remains byte-identical and install exits nonzero. |
| F001-FR-005 | Repeat installation safely. | F001-AC-005: Two installs yield one managed installation and unchanged unrelated files. |
| F001-FR-006 | Recover from partial failure. | F001-AC-006: Injected failure restores all preexisting files and leaves no claimed successful state. |
| F001-FR-007 | Update from a known version without accidental downgrade. | F001-AC-007: Update shows changed files, creates backup, rejects downgrade and rolls back failure. |
| F001-FR-008 | Uninstall only recorded PLC-owned artifacts. | F001-AC-008: Modified/user-created files and shared dependencies survive; ownership conflict is reported. |
| F001-FR-009 | Inspect five upstream integrations independently. | F001-AC-009: Report URL, pinned revision, license, install/verify method, host scope, observed state and reason/fallback; file presence never equals smoke PASS. |
| F001-FR-010 | Doctor reports host, toolchain, PLC version, path, config and integration issues. | F001-AC-010: Missing dependency or malformed state yields a nonzero diagnostic with remedy; no mutation. |
| F001-FR-011 | Keep v1.0 `init` and `check` project commands usable. | F001-AC-011: Baseline suite remains green and new state migration is explicit. |
| F001-FR-012 | Support interactive and non-interactive use. | F001-AC-012: Non-interactive mode never prompts and refuses unresolved choices; interactive mode confirms target and changes. |
| F001-FR-013 | Provide a read-only project status summary through the CLI. | F001-AC-013: For initialized state, status reports profile, project state, gate verdicts and integration smoke status; malformed or missing state returns a controlled nonzero error and does not modify project files. |

## Cross-cutting requirements

| ID | Requirement | Verification |
|---|---|---|
| F001-NFR-001 | No privilege elevation or global shell policy changes. | Test wrappers and inspect install commands on each OS. |
| F001-NFR-002 | No path escape through traversal, symlink or junction. | Adversarial filesystem tests on supported OS. |
| F001-NFR-003 | No unverified remote code execution. | Static review of all install/update flows; sources pinned and displayed. |
| F001-NFR-004 | No secrets in logs, manifests or backups. | Secret fixture test and review. |
| F001-NFR-005 | One canonical spec/task source and selective playbook loading. | Governance review and trace matrix. |

## Exclusions and unresolved decisions

No GUI, custom agent runtime or automatic upstream installation in first slice. Host-specific activation requires actual smoke evidence. The owner chose MIT for PLC. Exact release versions of five upstreams require review and lock before release. Rollback and user/project paths must be specified in plan before G3.
