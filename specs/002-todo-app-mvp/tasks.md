---

description: "Task list template for feature implementation"
---

# Tasks: Todo Application MVP

**Input**: Design documents from `/specs/002-todo-app-mvp/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/, tests/
- [x] T002 [P] Initialize Python project with requirements.txt (empty, using standard library only)
- [x] T003 [P] Create directory structure: src/models/, src/services/, src/cli/, src/lib/, tests/unit/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/models/task.py with id, title, description, completed, created_at
- [x] T005 Create storage module for JSON persistence in src/lib/storage.py
- [x] T006 Create base TaskService in src/services/task_service.py with empty methods
- [x] T007 Create error classes in src/lib/errors.py (ValidationError, NotFoundError)
- [x] T008 Create console interface skeleton in src/cli/todo_app.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks with title and optional description

**Independent Test**: Can successfully create a new task with a title and optional description, and verify it appears in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for task creation in tests/unit/test_task_service.py
- [ ] T010 [P] [US1] Unit test for validation error on empty title in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T011 [P] [US1] Implement Task model with validation in src/models/task.py
- [x] T012 [US1] Implement create_task method in src/services/task_service.py
- [x] T013 [US1] Implement add task functionality in src/cli/todo_app.py
- [x] T014 [US1] Add task creation to storage module in src/lib/storage.py
- [x] T015 [US1] Add validation for required fields in src/lib/errors.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to see all tasks with their titles and completion status in creation order

**Independent Test**: Can display a list of all tasks with their titles and completion status in the order they were created.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US2] Unit test for retrieving all tasks in tests/unit/test_task_service.py
- [ ] T017 [P] [US2] Unit test for empty task list handling in tests/unit/test_task_service.py

### Implementation for User Story 2

- [x] T018 [P] [US2] Implement get_all_tasks method in src/services/task_service.py
- [x] T019 [US2] Implement view task list functionality in src/cli/todo_app.py
- [x] T020 [US2] Add get all tasks to storage module in src/lib/storage.py
- [x] T021 [US2] Verify tasks are returned in creation order (newest last)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 4 - Mark Task as Complete (Priority: P1)

**Goal**: Enable users to toggle the completion status of any task with persistence

**Independent Test**: Can successfully toggle the completion status of a task and verify the change persists across sessions.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US4] Unit test for toggling task completion in tests/unit/test_task_service.py
- [ ] T023 [P] [US4] Unit test for persistence of completion status in tests/unit/test_task_service.py

### Implementation for User Story 4

- [x] T024 [P] [US4] Implement toggle_task_completion method in src/services/task_service.py
- [x] T025 [US4] Implement mark complete functionality in src/cli/todo_app.py
- [x] T026 [US4] Add update task to storage module in src/lib/storage.py
- [x] T027 [US4] Verify completion status persists after refresh/reload

**Checkpoint**: At this point, User Stories 1, 2, AND 4 should all work independently

---

## Phase 6: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to modify existing tasks by changing title and description

**Independent Test**: Can successfully update the title and description of an existing task and verify the changes are persisted.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US3] Unit test for updating task title in tests/unit/test_task_service.py
- [ ] T029 [P] [US3] Unit test for updating task description in tests/unit/test_task_service.py
- [ ] T030 [P] [US3] Unit test for non-existent task error in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T031 [P] [US3] Implement update_task method in src/services/task_service.py
- [x] T032 [US3] Implement update task functionality in src/cli/todo_app.py
- [x] T033 [US3] Add validation for task existence in src/lib/errors.py
- [x] T034 [US3] Verify update validation and error handling

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Enable users to remove tasks that are no longer relevant

**Independent Test**: Can successfully delete a task and verify it no longer appears in the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T035 [P] [US5] Unit test for deleting existing task in tests/unit/test_task_service.py
- [ ] T036 [P] [US5] Unit test for non-existent task error in tests/unit/test_task_service.py
- [ ] T037 [P] [US5] Unit test for permanent deletion in tests/unit/test_task_service.py

### Implementation for User Story 5

- [x] T038 [P] [US5] Implement delete_task method in src/services/task_service.py
- [x] T039 [US5] Implement delete task functionality in src/cli/todo_app.py
- [x] T040 [US5] Add delete task to storage module in src/lib/storage.py
- [x] T041 [US5] Verify deleted tasks are not recoverable

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T042 [P] Documentation updates in docs/
- [ ] T043 Code cleanup and refactoring
- [ ] T044 Performance optimization to ensure operations complete under 200ms for up to 1,000 tasks
- [ ] T045 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T046 Security hardening
- [ ] T047 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US4 but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for task creation in tests/unit/test_task_service.py"
Task: "Unit test for validation error on empty title in tests/unit/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Task model with validation in src/models/task.py"
Task: "Add validation for required fields in src/lib/errors.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1, 2, 4 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Task List)
5. Complete Phase 5: User Story 4 (Mark Task Complete)
6. **STOP and VALIDATE**: Test core functionality independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 4 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 4
   - Developer D: User Story 3
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence