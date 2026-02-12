# Implementation Plan: JWT Integration & Multi-User Security

**Branch**: `004-jwt-integration` | **Date**: 2026-02-08 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/004-jwt-integration/spec.md`

## Summary

Implement secure JWT authentication integration between frontend and backend systems, configure shared secrets via environment variables, enforce multi-user data isolation, and establish proper error handling for authentication failures. The solution uses Better Auth's JWT tokens which are validated by the FastAPI backend to ensure users only access their own data.

## Technical Context

**Language/Version**: Python 3.13+ (backend), TypeScript 5.x (frontend)
**Primary Dependencies**: FastAPI (backend), Next.js 16+ (frontend), Better Auth (JWT), PyJWT (backend validation)
**Storage**: Neon PostgreSQL (shared with existing Better Auth and backend tables)
**Testing**: pytest for backend, Jest/Vitest for frontend, integration tests for security flows
**Target Platform**: Web (frontend: http://localhost:3000, backend: http://localhost:8000)
**Project Type**: Web application (existing frontend + backend systems)
**Performance Goals**: JWT validation <50ms; secure API responses <200ms (SC-004)
**Constraints**: JWT tokens use HS256 algorithm with shared secret; 404 for cross-user access to prevent enumeration
**Scale/Scope**: Individual user isolation; supports 1000+ concurrent authenticated users

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Correctness | PASS | 12 functional requirements from spec; acceptance scenarios cover all security flows |
| II. Modularity | PASS | JWT validation as dependency; clear API boundaries; frontend/backend separation |
| III. Scalability | PASS | Architecture supports multi-user isolation without core logic changes |
| IV. Maintainability | PASS | Type hints, clear interfaces, documented security patterns |
| V. Security-by-Design | PASS | JWT validation, environment-based secrets, proper error handling |
| VI. AI-Native Integration | N/A | Phase III concern |

**Gate violations**: None. All applicable principles satisfied.

### Post-Design Re-check

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Correctness | PASS | JWT validation requirements match spec; multi-user isolation implemented |
| II. Modularity | PASS | JWT middleware dependency; API client wrapper; clear separation |
| III. Scalability | PASS | User isolation scales horizontally |
| IV. Maintainability | PASS | Well-documented security implementation |
| V. Security-by-Design | PASS | HS256 algorithm, proper 404 handling, env-based secrets |
| VI. AI-Native Integration | N/A | No changes |

## Project Structure

### Documentation (this feature)

```text
specs/004-jwt-integration/
├── plan.md              # This file
├── research.md          # Technology decisions and patterns
├── data-model.md        # JWT claims and user context entities
├── quickstart.md        # JWT integration setup instructions
├── contracts/           # API security contracts
└── tasks.md             # Implementation tasks (future)
```

### Source Code

```text
backend/
├── app/
│   ├── auth/
│   │   ├── jwt_handler.py    # JWT validation and decoding
│   │   ├── dependencies.py   # get_current_user dependency
│   │   └── middleware.py     # JWT verification middleware
│   ├── middleware/
│   │   └── error_handler.py  # Security-aware error handling
│   ├── repositories/
│   │   ├── user_repo.py      # User validation with JWT claims
│   │   └── task_repo.py      # Ownership-filtered queries
│   └── routes/
│       └── auth.py           # Authentication endpoints

frontend/
├── lib/
│   ├── auth-client.ts        # Better Auth client with JWT plugin
│   └── api-client.ts         # API client with JWT attachment
├── components/
│   └── auth/                 # Security-aware UI components
└── middleware.ts             # Route protection
```

**Structure Decision**: Web application with existing frontend and backend. Security enhancements applied to both systems with clear API boundaries. JWT integration spans both codebases but maintains separation of concerns.

## Key Technical Decisions

### 1. JWT Integration Architecture (Research Decision 1)

Better Auth issues JWT tokens from frontend which are validated by FastAPI backend using shared `BETTER_AUTH_SECRET`. Uses HS256 symmetric signing algorithm for simplicity and performance.

**Flow**: User signs in → Better Auth creates JWT with `sub` claim → Frontend includes `Authorization: Bearer <token>` → Backend validates signature and extracts user ID → Backend enforces ownership.

### 2. Multi-User Isolation (Research Decision 2)

Backend enforces ownership by comparing JWT's `sub` claim with resource owner ID. Returns HTTP 404 (not 403) to prevent ID enumeration attacks.

**Implementation**: Repository methods accept `owner_id` parameter and filter queries accordingly; missing resources return 404 regardless of actual existence.

### 3. JWT Validation Middleware (Research Decision 3)

Centralized FastAPI dependency for JWT validation that extracts user information and provides it to route handlers.

**Benefits**: Single validation logic; consistent error handling; easy testing; clear ownership enforcement.

### 4. Environment Configuration (Research Decision 4)

JWT secret configured via `BETTER_AUTH_SECRET` environment variable accessible to both frontend and backend.

**Security**: No hardcoded secrets; consistent configuration across environments; easy rotation.

### 5. Error Handling Strategy (Research Decision 5)

Different HTTP status codes for different authentication failures: 401 for invalid tokens, 404 for ownership violations.

**Security**: Prevents information disclosure; clear separation of authentication vs authorization errors.

### 6. Frontend Integration Pattern (Research Decision 6)

API client wrapper automatically retrieves JWT from Better Auth and attaches to requests. Handles 401 responses by redirecting to login.

**User Experience**: Seamless authentication flow; automatic re-authentication on token issues.

## Agent Assignment

| Agent | Scope |
|-------|-------|
| `auth-security-guardian` | JWT validation logic, security patterns, error handling |
| `backend-agent` | FastAPI middleware, repository ownership filtering |
| `frontend-architect` | API client integration, route protection |

## Implementation Phases

### Phase 1: JWT Middleware & Validation (Security Foundation)
- Implement JWT validation dependency in FastAPI
- Create JWT handler for token verification and decoding
- Configure environment variable loading for shared secret
- Implement proper error responses for authentication failures

### Phase 2: API Security & Data Isolation
- Update all repository methods to accept and validate `owner_id`
- Filter all queries by authenticated user
- Ensure 404 responses for cross-user access attempts
- Test ownership enforcement with multiple user accounts

### Phase 3: Frontend Integration
- Update API client to automatically attach JWT tokens
- Handle 401 responses with graceful redirect to login
- Ensure frontend only displays user-specific data
- Test complete authentication flow end-to-end

### Phase 4: Environment & Configuration
- Document environment variable requirements
- Update .env files with proper JWT secret configuration
- Verify consistent behavior across development environments
- Test configuration validation

### Phase 5: Testing & Validation
- Integration tests for frontend-backend JWT flow
- Multi-user isolation validation
- Token expiration and renewal handling
- Security penetration testing for common attack vectors

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| JWT secret mismatch | Authentication failures across systems | Validate shared secret configuration early; consistent deployment process |
| Token timing attacks | Security vulnerability | Use constant-time comparison for token validation |
| Information disclosure via error messages | User enumeration | Consistent error messages; 404 for ownership issues |
| Token expiration during operations | User experience issues | Implement token refresh logic; graceful re-authentication |

## Complexity Tracking

No constitution violations. No complexity justifications needed.
