# Evidence Provenance and Verification Records

## Purpose

Make the origin and verification status of every material engineering result clear. A report must not make user-provided claims look like agent-observed facts.

## Evidence labels

Use these labels consistently:

- **Agent-observed:** the agent directly inspected the file, tool output, command result, or service response in this session. Include the source or command where useful.
- **User-reported:** the user supplied the result, screenshot, log, or statement. Attribute it to the user; do not imply independent verification.
- **Not verified:** relevant evidence is absent, incomplete, inaccessible, or ambiguous.
- **Not executed:** the check or operation was not run. Give the reason.
- **Recommended:** a proposed action or command that has not been executed.

A user-provided log can be summarized as user-reported evidence. It becomes agent-observed only if the agent independently obtains and inspects the output through an available tool.

## Evidence record

For each important check, capture:
- Claim/check.
- Evidence source and provenance label.
- Exact command, file, URL, or tool operation when applicable.
- Observed/reported result.
- Timestamp or commit/revision when available.
- Limitations and follow-up required.

Do not fabricate timestamps, command output, file paths, test names, exit codes, or deployment state.

## Status mapping

Use explicit states:
- Passed — agent-observed successful result.
- Failed — agent-observed failure.
- Reported passed/failed — supplied by the user, not independently verified.
- Not run — no execution occurred.
- Blocked — execution was attempted or planned but could not proceed for a stated reason.
- Unknown — insufficient information to classify.

Do not use a single "all clear" status when any required check is failed, blocked, not run, or unknown.

## Reports and summaries

Separate:
1. What was directly inspected or executed.
2. What the user reported.
3. What remains unverified.
4. Recommendations and next actions.

When evidence conflicts, preserve the conflict and request the smallest additional artifact needed to resolve it. Never upgrade evidence provenance merely because a claim is plausible.
