# Security Guidelines

Use secure defaults and threat-model sensitive flows.

- Apply least privilege and deny by default.
- Authenticate identities and authorize every protected operation.
- Validate and normalize untrusted input.
- Use parameterized database operations.
- Protect sessions and cookies using platform-appropriate controls.
- Apply CSRF protections where relevant.
- Store secrets outside source control.
- Keep dependencies updated and review their provenance.
- Avoid logging tokens, passwords, or sensitive personal data.
- Define backups, retention, and incident response for production systems.

This checklist is guidance, not a security certification.
