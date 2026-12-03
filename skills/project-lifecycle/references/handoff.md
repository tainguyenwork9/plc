# Handoff / Resume / Status
Handoff is repository-based, not chat-based. Read `.plc/STATUS.md`, `.plc/state.json`, `.plc/HANDOFF.md` and native specs/tasks; no need for full chat. Do not store passwords/API keys/account sessions. No claims of actual external agent orchestration without host support.

## Handoff
1. Record goal, active feature/task, profile, approved scope, branch, commit, worktree path (relative where possible), dirty changes, baseline test status, relevant source/spec links, current gate, blocked items, assumptions, decisions, evidence commands/logs, next exact action. Distinguish implemented vs verified. Include files not to touch and permissions still needed. Record graph baseline, refresh if useful and allowed.
2. Developer writes implementation/evidence; reviewer writes findings and approval status; neither invents owner decisions. State/STATUS only canonical status index, native tasks canonical work list. Do not claim concurrent lock from Markdown; coordinate worktrees/task ownership in real host or manually; one writer for each task.
3. Update handoff after significant change and before switching sessions. No automatic commit, push or stash.

## Resume
1. Read repo instructions, state/STATUS/HANDOFF, approved spec/plan/tasks; check actual git status/commit/worktree. Compare handoff baseline, inspect diff and existing test evidence; graph stale -> refresh if justified. Never blindly trust report from previous agent.
2. Identify smallest next unblocked task, confirm approvals and missing dependencies. If new user scope conflicts, create CR or ask only material clarification. Do not redo verified work unless baseline drift or changed requirements warrant it.
3. Run focused baseline checks as allowed; follow router by current gate. Report actual progress. Status-only request -> read-only, distinguish state metadata from observed verification, no new tests unless authorized.
