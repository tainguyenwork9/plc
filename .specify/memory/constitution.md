# PLC constitution — draft v1.1

Status: draft, owner approval pending. Canonical feature requirements live in `specs/<feature>/spec.md`; canonical tasks in that feature's `tasks.md`. This constitution governs PLC's own development and does not claim a native Spec Kit run.

1. Evidence precedes quality claims. A copied skill is not an activated skill; a mock is not integration proof; a configured CI job is not a passed job.
2. Preserve user state. Install/update/uninstall must reject ambiguous ownership, protect unrelated files and provide recoverable rollback.
3. One source of truth per artifact and one executor per task. Reopen affected gates when approved requirements change.
4. Use the smallest correct implementation, but never omit security, test, accessibility or required behavior to make it smaller.
5. Pin reviewed upstream revisions and keep upstream installation independent. Verify licenses and hook permissions before use.
6. Record PASS, FAIL, SKIP, BLOCKED and NOT_RUN separately. Production release requires independent review and exact artifact evidence.
7. No publish, tag or deployment without owner authorization for the exact version and target.

Amendments require reason, affected requirement IDs, impact analysis and owner decision. PLC repository license remains an explicit owner choice.
