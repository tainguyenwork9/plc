# PLC v1.1 risk register

| ID | Severity | Risk / trigger | Mitigation and release condition | Status |
|---|---|---|---|---|
| R-01 | Critical | Installer overwrites or deletes another skill/config. | Owned-file inventory; conflict refusal; rollback and uninstall tests on each supported OS. | Open |
| R-02 | High | Symlink/junction or path traversal escapes project/user target. | Canonical path and link checks at write/delete time; adversarial tests. | Open |
| R-03 | High | Upstream documented route mistaken for verified integration. | Separate discovered, installed, invoked, smoke statuses; exact revision evidence. | Open |
| R-04 | High | Conflicting executor or duplicated backlog causes drift. | Single canonical Spec Kit tasks and one executor; trace review at G3/G5. | Open |
| R-05 | High | Moving dependency or license mismatch in release. | Immutable lock, exact-license review, update diff, explicit acceptance. | Open |
| R-06 | Medium | Different shell/agent behavior breaks install. | Windows/Linux/macOS CI plus real host smoke; unsupported targets labelled. | Open |
| R-07 | Medium | Stale graph or inferred relationship drives incorrect edits. | Record baseline, verify source edges and refresh selectively. | Open |
| R-08 | Medium | Excessive documentation/context use reduces usability. | Canonical artifacts, selective templates and lazy playbooks. | Open |
| R-09 | Medium | Third-party attribution in release artifact could be incomplete. | Owner selected MIT and PLC LICENSE was added; review installed upstream license/NOTICE obligations if redistribution changes. | License decision closed; attribution review open |
| R-10 | Medium | Malformed managed inventory JSON root causes doctor/update/uninstall to emit an uncaught traceback (VR-035). | Validate the inventory root type and return a controlled error; add regression cases for each affected command. | Open |

No risk is closed merely by this audit. Release readiness remains NOT READY until controls and evidence exist.
