# Integration gaps and ownership

| ID | Gap | Proposed contract / evidence needed |
|---|---|---|
| IG-01 | No dependency manifest or immutable lock | Record URL, selected release/commit, license, install route, supported host and verification command per upstream. Validate lock schema; do not auto-install moving HEAD. |
| IG-02 | No actual upstream detection | Doctor must distinguish discovered executable/skill from a successful read-only invocation. Preserve `unchecked`, `fallback`, `blocked`; never set `native` from file presence alone. |
| IG-03 | Canonical artifacts can conflict | Spec Kit owns spec/plan/tasks; Superpowers contributes method and task execution notes. One task owner and executor at a time; Graphify is an index, Unslop only UI, Ponytail a simplicity check. |
| IG-04 | Host activation unknown | Per-host adapter needs path discovery, install scope, activation smoke and restart notes. Unknown hosts remain manual/untested. |
| IG-05 | No safe installer lifecycle | Shared Python core can reuse `plc.py` concepts; wrappers only launch it. Require managed inventory, no overwrite, atomic staging/rollback, update and uninstall scoped to owned files. |
| IG-06 | No trace from requirements to evidence | Feature IDs, acceptance, task, test and evidence links must be checked by gate validation. Existing `check` only checks metadata shape. |
| IG-07 | Version drift in instructions | Current README and integrations page have commands but no lock; release guide must match tested pinned versions. |

Implementation sequence: specification and Development Readiness Gate; managed installer core; integration detection/contracts; host activation probes; CLI/docs; cross-platform tests and CI; release gate. Each integration remains independent so unavailable optional tools do not silently pass.
