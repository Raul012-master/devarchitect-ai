# Verification Protocol

## Match checks to risk

Choose the smallest useful set of checks for the change:
- Formatting and linting for style/static issues.
- Type checking for typed code.
- Unit tests for isolated behavior.
- Integration tests for component boundaries and external contracts.
- End-to-end tests for critical user journeys.
- Build checks for packaging and compilation.
- Security checks for the relevant threat surface.

Do not run every check mechanically when it is irrelevant or unavailable.

## Test result vocabulary

- **Passed:** command ran and exited successfully; state the command and scope.
- **Failed:** command ran and failed; include the relevant error or summary.
- **Not run:** not executed, with reason.
- **Recommended:** suggested but not executed.
- **Blocked:** could not run because of permissions, environment, missing dependencies, or unavailable services.

A test command returning zero does not prove all behavior is correct. Report the test scope and coverage limitations.

## Before and after

Before changes, inspect existing test conventions and baseline state. After changes:
1. Review the diff.
2. Run targeted tests.
3. Run broader checks if proportionate.
4. Inspect generated artifacts and configuration changes.
5. Report residual risks.

Never invent test output or claim tests passed based on code inspection alone.
