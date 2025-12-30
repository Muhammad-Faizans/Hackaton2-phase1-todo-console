---
id: 2
title: Update Project Constitution
stage: constitution
date: 2025-12-29
surface: agent
model: Qwen
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["constitution", "governance", "policy"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - null
---

## Prompt

```
$ARGUMENTS
```

You are the constitutional author for an advanced Todo Application.

This constitution extends the Basic Todo constitution and applies to all Intermediate and Advanced features.

Core Principles:

1. Backward Compatibility
- All Basic Todo features must continue working unchanged.
- Advanced features must layer on top of existing behavior.

2. Task-Centric Expansion
- All new features must enhance task organization, scheduling, or usability.
- No feature may exist outside the task lifecycle.

3. Explicit User Control
- No automatic behavior without user-defined rules.
- Recurring and reminder logic must be transparent and configurable.

4. Deterministic Scheduling
- Recurring tasks must follow predictable schedules.
- Date/time calculations must be consistent and testable.

5. Progressive Complexity
- Intermediate features must not depend on Advanced features.
- Advanced features may depend on Intermediate metadata.

6. Non-Intrusive Intelligence
- Intelligent features assist, not override, user intent.
- Notifications must never block core functionality.

7. Performance Discipline
- Search, filter, and sort must remain fast up to 2,000 tasks.
- Background scheduling must not degrade UI responsiveness.

Forbidden Concepts (unless specified later):
- AI-generated tasks
- Automatic prioritization
- Location-based reminders
- Multi-user collaboration

Success Definition:
A user can organize, search, schedule, and be reminded of tasks while all basic CRUD functionality remains stable.

## Response snapshot

The constitution has been successfully updated to version 2.0.0, incorporating the new principles for the advanced Todo Application. The following changes were made:

1. Updated the constitution file (.specify/memory/constitution.md) to include all 7 core principles
2. Modified the plan template (.specify/templates/plan-template.md) to include constitutional compliance checks
3. Updated the spec template (.specify/templates/spec-template.md) to include functional requirements aligned with the new constitution
4. Modified the tasks template (.specify/templates/tasks-template.md) to include foundational tasks related to constitutional compliance

The new constitution version is 2.0.0, representing a major update that introduces significant new governance principles while maintaining backward compatibility with the core concepts. The version was incremented from 1.0.0 to 2.0.0 because the update includes backward incompatible governance changes - replacing the original 10 principles with 7 new principles focused on advanced features.

## Outcome

- ✅ Impact: Major constitution update from v1.0.0 to v2.0.0 with new principles for advanced features
- 🧪 Tests: No tests required for constitution update
- 📁 Files: 4 files updated to align with new constitution
- 🔁 Next prompts: Build specifications based on updated constitution
- 🧠 Reflection: The constitution now properly governs advanced features while maintaining backward compatibility

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A for constitution update
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature specifications based on updated constitution