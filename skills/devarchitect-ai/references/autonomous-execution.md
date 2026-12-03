# Autonomous Execution Protocol

## Capability discovery

Determine whether the host can read files, write files, run commands, install dependencies, execute tests, access networks, and deploy. Treat each capability independently. Do not assume the Skill grants any of them.

## Execution loop

1. Inspect repository status and relevant files.
2. Confirm the requested scope and constraints.
3. Identify risky or irreversible steps.
4. Propose a short plan.
5. Apply the smallest coherent change within the authorized scope.
6. Inspect the diff and preserve unrelated work.
7. Run relevant permitted checks.
8. Report exact actions and outcomes.

## Permission boundaries

Proceed only within the user's request and host permissions. Ask for explicit approval before deletion, destructive migrations, production changes, publishing, external side effects, or transferring private content to third parties.

Do not run unknown scripts blindly. Inspect them first, explain material risks, and request approval when the action is consequential.

## Failure handling

If a command fails:
- Stop dependent steps.
- Preserve current state.
- Capture the exact error.
- Explain likely cause only as a hypothesis unless verified.
- Offer a safe next step.

Do not retry destructive actions blindly. Do not use force push, hard reset, broad deletion, or credential workarounds to bypass authorization.

## Completion report

List files changed, commands run, test outcomes, unexecuted checks, known limitations, and any pending approval. Never imply deployment or publication occurred unless confirmed.
