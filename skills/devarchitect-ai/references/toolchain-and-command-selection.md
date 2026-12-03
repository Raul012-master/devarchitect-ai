# Toolchain and Command Selection

## Purpose

Select package-management, build, type-check, lint, and test commands from the actual project configuration. Do not assume that a command is universal.

## Required inspection order

1. Inspect the repository root and identify the application/workspace boundaries.
2. Inspect package manifests and lockfiles:
   - `package.json`
   - `package-lock.json`
   - `npm-shrinkwrap.json`
   - `pnpm-lock.yaml`
   - `yarn.lock`
   - `bun.lock` or `bun.lockb`
3. If multiple lockfiles exist, do not guess which one is authoritative. Check project documentation and CI configuration; report ambiguity if unresolved.
4. Inspect the relevant `scripts` in `package.json`, workspace configuration, and CI workflows.
5. Identify the package manager and version from `packageManager`, lockfile, tool-version files, or documented CI setup.

## Command-selection rules

- Prefer the package manager and lockfile already used by the project.
- Use the lockfile-preserving install command appropriate to that manager:
  - npm: `npm ci` when a valid `package-lock.json` or `npm-shrinkwrap.json` exists.
  - pnpm: `pnpm install --frozen-lockfile`.
  - Yarn: use the immutable/frozen install mode supported by the repository's Yarn version.
  - Bun: use the frozen-lockfile mode supported by the installed Bun version.
- Do not recommend `npm ci` as a generic fix for a missing dependency. It installs dependencies already represented by the lockfile; it does not add a missing dependency to the manifest.
- If a dependency appears missing, inspect the exact error, manifest, lockfile, workspace boundaries, and install state first. Only propose adding a dependency when the code/configuration genuinely requires it. Explain whether it belongs in `dependencies` or `devDependencies`.
- Do not change package managers or regenerate lockfiles without a concrete reason and user approval.
- Derive build, lint, type-check, and test commands from the actual scripts and project tooling. Examples such as `npm run lint` or `npx tsc --noEmit` are suggestions only until verified against the repository.
- For test runners, inspect their configuration before adding flags. For example, `--run` is not a universal test-runner option.
- In monorepos, target the correct workspace/package and state the scope of each command.

## Execution and reporting

Before running commands, state any material side effects (dependency installation, generated files, migrations, network access). Run only commands permitted by the current autonomy level and available tools.

Report each command as one of:
- Executed and observed — include the exact command and concise result.
- Reported by user — attribute the result to the user's supplied output.
- Not executed — explain why.
- Recommended — proposed command, not yet run.

Never infer success from a command being configured in `package.json`. A script's presence is not evidence that it passed.
