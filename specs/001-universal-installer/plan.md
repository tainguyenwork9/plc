# F001 architecture plan (draft)

## Components

One Python core owns manifest validation, destination mapping, inventory, transaction and diagnostics. `install.ps1` and `install.sh` only locate a supported Python runtime and forward arguments/exit status. The existing `plc.py init/check` remain available; installer commands may be split into focused modules if needed. No dynamic plugin engine.

## Data and trust boundary

Release manifest declares PLC files and five upstream contracts at immutable revisions. Local installation inventory records the exact files PLC created, hashes and version. Input paths and manifest are untrusted. Reject absolute/traversal destinations, symlink/junction traversal and files outside selected root. Stage files under selected root, verify content, then promote; backup any PLC-managed prior version and restore on failed promotion. Never overwrite an unowned file. Uninstall compares ownership/hash and preserves altered files.

## ADR-001: upstream ownership

Status: proposed. PLC installs its own skill only and reports pinned official upstream installation instructions. Rationale: each upstream has host-specific installer/plugin/hook semantics and independent updates. Consequence: native capability requires a separate smoke record; one-click installation of all five is deferred. Owner approval at G2 pending.

## Gate

G2 and G3 pending. Open items: exact host path mapping/activation method; verification of immutable upstream pins on all claimed hosts; transaction edge cases. Owner chose MIT for PLC and LICENSE was added. See `checklists/readiness.md`.
