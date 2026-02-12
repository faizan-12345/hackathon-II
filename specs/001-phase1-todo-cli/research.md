# Research: Todo In-Memory Python Console Application (Phase I)

**Feature**: 001-phase1-todo-cli
**Date**: 2026-02-07
**Status**: Complete

## Research Summary

All technical decisions for Phase I have been resolved. No external research required due to the constrained scope (standard library only, in-memory storage).

## Resolved Decisions

### R1: Python Version Selection

**Decision**: Python 3.13+

**Rationale**:
- Specified in NFR-001
- Latest stable Python with improved error messages
- Full dataclass and typing support
- No compatibility concerns (greenfield project)

**Alternatives Considered**:
- Python 3.11/3.12: Would work but 3.13+ specified in requirements

### R2: Package Manager Selection

**Decision**: UV

**Rationale**:
- User-specified in plan request
- Fast, modern Python package manager
- Compatible with pyproject.toml standard
- Supports development dependencies for pytest

**Alternatives Considered**:
- pip + venv: Works but UV is faster and modern
- Poetry: Heavier than needed for this project
- PDM: Good alternative but UV specified

### R3: Testing Framework

**Decision**: pytest

**Rationale**:
- Industry standard for Python testing
- Simple assertion syntax
- Fixture support for test setup
- Development dependency only (not bundled with app)

**Alternatives Considered**:
- unittest: Standard library but more verbose
- nose2: Less community support than pytest

### R4: Data Storage Pattern

**Decision**: Dictionary with integer keys

**Rationale**:
- Simplest in-memory structure for key-value storage
- O(1) lookup by task ID
- Matches database primary key pattern for Phase II transition
- Separate counter for ID generation prevents reuse

**Alternatives Considered**:
- List with index: ID would change on delete
- Named tuple: Less flexible than dataclass
- SQLite in-memory: Overkill for Phase I

### R5: CLI Input Pattern

**Decision**: Menu-driven with numbered options

**Rationale**:
- Specified in FR-001
- Simplest for new users (SC-004)
- No argument parsing complexity
- Uses standard `input()` function

**Alternatives Considered**:
- argparse/click: Better for power users but requires learning
- REPL with commands: More complex to implement

### R6: Architecture Pattern

**Decision**: Three-layer (CLI → Service → Storage) with abstract interface

**Rationale**:
- Constitution Principle II (Modularity) requires layer separation
- Constitution Principle III (Scalability) requires swappable storage
- Clear boundaries enable independent testing
- NFR-005 explicitly requires separation of concerns

**Alternatives Considered**:
- Single module: Violates modularity principle
- Repository pattern: Overkill for Phase I scope
- Event-driven: Unnecessary complexity

## No External Dependencies Required

Per NFR-002, the application uses only Python standard library:

| Standard Library Module | Purpose |
|------------------------|---------|
| `dataclasses` | Task model definition |
| `datetime` | Task creation timestamp |
| `typing` | Type hints |
| `abc` | Abstract base class for storage interface |
| `enum` | Task status enumeration |

## Development Dependencies (via UV)

| Package | Purpose | Version |
|---------|---------|---------|
| pytest | Unit and integration testing | latest |
| pytest-cov | Coverage reporting (optional) | latest |

## Open Questions

None. All technical decisions resolved for Phase I scope.

## References

- [Python 3.13 Release Notes](https://docs.python.org/3.13/whatsnew/3.13.html)
- [UV Package Manager Documentation](https://github.com/astral-sh/uv)
- [pytest Documentation](https://docs.pytest.org/)
