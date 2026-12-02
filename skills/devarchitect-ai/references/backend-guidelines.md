# Backend Guidelines

- Validate all untrusted input at system boundaries.
- Enforce authorization on the server, not only in the UI.
- Use consistent HTTP semantics and error responses.
- Apply rate limits and abuse controls where appropriate.
- Keep secrets in managed environment configuration.
- Avoid leaking stack traces or sensitive data in responses.
- Add structured logs without recording credentials or unnecessary personal data.
