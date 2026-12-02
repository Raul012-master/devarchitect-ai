# Testing Strategy

Use a risk-based testing pyramid:
- Unit tests for deterministic business logic.
- Integration tests for database, API, and service boundaries.
- End-to-end tests for critical user journeys.
- Security and performance tests where risk warrants them.

For each test, define setup, action, expected result, and cleanup. Include negative cases, boundary values, authorization failures, and error handling. Report only tests actually executed as executed.
