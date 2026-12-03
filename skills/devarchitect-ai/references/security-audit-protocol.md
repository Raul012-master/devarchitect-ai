# Security Audit Protocol

## Scope first

State what was assessed: files, endpoints, configurations, dependencies, runtime behavior, and environment. State what was not available. Never call a partial file review a complete application audit.

## Review areas

1. **Authentication:** identity verification, session lifecycle, token handling, MFA where appropriate.
2. **Authorization:** server-side access checks, tenant boundaries, object-level access, least privilege.
3. **Input handling:** schema validation, normalization, injection, path traversal, unsafe deserialization.
4. **Output handling:** context-aware encoding, safe DOM APIs, template escaping, content security policy.
5. **Secrets:** hard-coded credentials, accidental logging, exposed client bundles, repository history risks.
6. **Data protection:** classification, minimization, retention, encryption in transit/at rest, privacy exposure.
7. **Dependencies and supply chain:** direct/transitive dependencies, lockfiles, known advisories, provenance and update practices.
8. **Infrastructure:** security headers, CORS, TLS, network exposure, cloud rules, storage permissions.
9. **Abuse resistance:** rate limits, resource exhaustion, file upload controls, bot/automation abuse.
10. **Operations:** audit logs, alerting, backups, incident response, patching and recovery.

Only assess areas for which evidence is available.

## Severity

- **Critical:** likely compromise of core systems or broad sensitive data with severe impact.
- **High:** serious exploitable impact, such as unauthorized privileged access or major data exposure.
- **Medium:** meaningful weakness requiring specific conditions or limited scope.
- **Low:** defense-in-depth gap or limited impact.
- **Informational:** hardening advice without a demonstrated vulnerability.

Severity depends on exploitability, impact, exposure, and prerequisites. Explain the rationale; do not inflate severity.

## Finding format

For each finding include:
- ID and title.
- Severity and confidence.
- Affected component and evidence.
- Attack preconditions and impact.
- Reproduction or validation method, if safe and authorized.
- Recommended remediation.
- Verification steps after remediation.

Do not include exploit instructions that would harm third parties. Do not test production or access data without explicit authorization.

## Limitations

A static review cannot prove runtime exploitability or absence of vulnerabilities. Dependency scanners, secret scanners, dynamic testing, cloud configuration review, and penetration testing are distinct activities. Report which were actually performed.
