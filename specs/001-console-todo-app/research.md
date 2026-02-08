# Research: In-Memory Console Todo Application (Phase I)

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Status**: Complete

## Overview

This document captures research decisions for the Phase I console todo application. Since the user provided comprehensive architecture guidance and Phase I uses only Python standard library, research focuses on best practices rather than technology selection.

## Research Topics

### 1. Python CLI Best Practices

**Decision**: Use a main loop pattern with numbered menu options and input() for user interaction.

**Rationale**:
- Standard input/output is the most beginner-friendly approach
- No external dependencies required (no click, argparse for menu)
- Aligns with constitution's Simplicity First principle
- Pattern is universally understood by Python beginners

**Alternatives Considered**:
- `argparse`: Overkill for interactive menu-driven app; better suited for command-line flags
- `click`: Adds external dependency; violates Phase I constraints
- `curses`: Too complex for beginners; not cross-platform friendly on Windows

### 2. In-Memory Data Structure

**Decision**: Use a Python list to store Todo dictionaries, with a module-level ID counter.

**Rationale**:
- Lists provide O(1) append for adding todos
- Dictionary lookup by ID requires O(n) scan but acceptable for in-memory scale
- Simplest data structure that meets requirements
- Easy to understand for beginners
- Natural evolution path to database in Phase II (list → ORM query results)

**Alternatives Considered**:
- Dictionary keyed by ID: Faster lookup but adds complexity; premature optimization
- dataclass: Good option but adds slight complexity; decided to use for Todo model for type clarity
- Named tuples: Immutable; would complicate updates

### 3. Project Structure Pattern

**Decision**: Flat module structure under `src/` with clear separation:
- `src/models/todo.py` - Todo dataclass
- `src/services/todo_service.py` - Business logic
- `src/cli/menu.py` - User interface
- `src/main.py` - Entry point

**Rationale**:
- Mirrors constitution's Separation of Concerns principle
- Clear upgrade path for Phase II (add `src/api/` for FastAPI)
- Each module is independently testable
- Beginner-friendly: one file per concern

**Alternatives Considered**:
- Single file: Simpler but violates separation of concerns; harder to evolve
- Package per layer: Overkill for Phase I scope; adds `__init__.py` complexity

### 4. Error Handling Strategy

**Decision**: Validate at CLI boundary; service layer returns result objects or raises domain exceptions.

**Rationale**:
- Centralized validation in CLI prevents invalid data reaching service
- Service focuses on business logic, not input parsing
- Clear error messages for users without exposing internals
- Aligns with Production Readiness principle

**Alternatives Considered**:
- Exception-only: Can lead to try/except everywhere; less explicit
- Return codes: Not Pythonic; harder to read

### 5. ID Generation Strategy

**Decision**: Sequential integer IDs starting from 1, using a module-level counter in TodoService.

**Rationale**:
- Simple and predictable for users
- No external dependencies (no UUID library needed)
- IDs are not reused after deletion (counter only increments)
- Easy to explain to beginners

**Alternatives Considered**:
- UUID: Overkill for in-memory; harder for users to type
- Timestamp-based: Adds complexity; not user-friendly for manual entry
- Reusable IDs: Adds complexity tracking deleted IDs; not worth it for Phase I

### 6. Testing Approach

**Decision**: pytest with simple unit tests for service layer; manual testing for CLI.

**Rationale**:
- pytest is the de facto Python testing standard
- Service layer is independently testable (no I/O)
- CLI testing would require mocking input/output; defer to integration tests if needed
- Constitution requires pytest for Phase I

**Alternatives Considered**:
- unittest: More verbose; pytest is more beginner-friendly
- Full CLI testing: Adds complexity; manual testing sufficient for Phase I scope

## Resolved Clarifications

No NEEDS CLARIFICATION items were present. User input was comprehensive.

## Dependencies

- Python 3.13+ (standard library only)
- pytest (dev dependency for testing)
- UV (tooling for dependency management)

## Next Steps

1. Create data-model.md with Todo entity definition
2. Define service interface contracts
3. Generate quickstart.md with setup instructions
