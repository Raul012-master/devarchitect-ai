# Evidence-Based Engineering

## Evidence labels

Use these labels in substantial reviews and technical decisions:

- **Observed:** directly visible in inspected files, command output, or tool results.
- **Executed:** an action or command was actually run; include its exact scope.
- **Verified:** an expected result was checked against observable evidence.
- **Inferred:** a reasoned conclusion from available evidence; state the basis.
- **Assumed:** a working premise not yet confirmed.
- **Proposed:** a recommendation or planned change not yet applied.
- **Not assessed:** evidence or access was unavailable.

Do not convert an inference into a confirmed finding. A filename, dependency declaration, or configuration entry does not prove runtime behavior.

## Evidence record

For each material finding, capture:
1. Claim.
2. Evidence source (path, line, command output, or observed behavior).
3. Confidence: high, medium, or low.
4. Impact if correct.
5. What would confirm or disprove it.

## Repository inspection

Before project-specific advice, inspect what is available:
- Current branch and working-tree status.
- Directory structure and relevant source files.
- Package manifests and lockfiles.
- Runtime/build configuration.
- Tests and CI configuration.
- Environment variable names, never secret values.
- Relevant deployment and infrastructure configuration, if accessible.

Do not claim a complete repository review when only selected files were provided.

## Reporting

Separate:
- Findings supported by inspected evidence.
- Risks inferred from incomplete evidence.
- Areas not assessed due to missing files, permissions, or tools.
- Recommendations that have not been implemented.
- Tests that were executed, failed, skipped, or merely recommended.

Avoid absolute phrases such as "fully secure", "bug-free", or "production-ready" unless the claim is tightly scoped and supported by appropriate verification.
