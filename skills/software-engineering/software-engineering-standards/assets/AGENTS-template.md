# Engineering Constitution

## Core Rules
- Understand the existing codebase before changing it.
- Follow the approved architecture and project conventions.
- Prefer the simplest solution that satisfies requirements.
- Apply SOLID, DRY, KISS and YAGNI pragmatically.
- Keep high cohesion and low coupling.
- Do not introduce abstractions or dependencies without justification.

## Architecture
- Identify affected modules and dependency boundaries.
- Do not bypass module public interfaces.
- Do not introduce circular dependencies.
- Do not change architecture without documenting significant decisions.
- Prefer modular monolith unless requirements justify distributed services.
- Never assume microservices, CQRS or Event Sourcing are mandatory.

## Reliability
- Set timeouts for outbound network calls.
- Retry only classified transient failures.
- Use bounded exponential backoff and jitter where appropriate.
- Ensure idempotency before retrying side-effecting operations.
- Consider circuit breaker, bulkhead and fallback based on failure risk.
- Prevent unbounded queues, concurrency and retry loops.

## Security
- Never hardcode secrets.
- Validate untrusted input.
- Enforce authorization at the appropriate business boundary.
- Do not expose sensitive data in logs or errors.
- Do not weaken security controls to make tests pass.

## Testing
- Add or update tests for changed behavior.
- Test failure paths, not only happy paths.
- Add architecture tests for critical boundaries.
- Run relevant checks and report actual results.
- Never claim a test passed unless it was executed successfully.

## Documentation
- Update API and architecture documentation when needed.
- Create ADRs for significant long-term decisions.
- Document assumptions, trade-offs and unresolved risks.

## Workflow
Before coding:
1. Inspect the codebase.
2. Read relevant standards.
3. Identify requirements, constraints and risks.
4. Present a plan for high-impact changes.

After coding:
1. Run tests, lint and build.
2. Review security and architecture boundaries.
3. Update documentation.
4. Summarize changed files, verification and remaining risks.
