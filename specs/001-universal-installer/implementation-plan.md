# F001 execution notes (draft)

Use `tasks.md` as the only backlog. For each task: add a failing behavior test, observe expected failure, implement the smallest change, rerun focused and full suites, record command/exit/environment/commit in `evidence/`, review diff and update traceability. Suggested order T-001 → T-002 → T-003 → T-004; T-005 and T-006 depend on core interfaces; T-007/T-008 close verification. Do not start T-001 until G3 passes.

Review focus: preexisting skill name collision; symlink replacement during install; interrupted update; corrupted ownership manifest; host path changes between versions. Each belongs in its owning task's negative tests.
