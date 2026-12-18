# Engineering Decision Log

## DEC-001 — Agent Development Guidelines

**Decision:** Introduce a repository-level AGENTS.md file.

**Reason:** The initial agent implementation introduced structural and technical decisions that had not been explicitly agreed upon.

**Expected Benefit:** More consistent agent behaviour, improved readability and stronger human oversight.

**Status:** Implemented through PR #4.

## DEC-002 — Separation of Responsibilities

**Decision:** Maintain separate learning and development agent conversations.

**Reason:** Separate software implementation from human learning, requirements engineering and independent code review.

**Status:** Adopted.

## DEC-003 — Code Simplicity

**Decision:** Prioritise readable and maintainable Python code while retaining necessary professional practices.

**Reason:** The human engineer must be able to understand, verify and maintain AI-generated software.

**Constraint:** Simplification must not compromise correctness, security, data integrity or monetary precision.

**Status:** Adopted.

## DEC-004 — Git Branching Strategy

**Decision:** Use task-specific branches and pull requests for changes after initial repository setup.

**Reason:** Maintain a stable main branch, isolate changes and preserve review history.

**Status:** Adopted.