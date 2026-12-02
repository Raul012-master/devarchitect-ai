# Contributing / Cómo contribuir

Thank you for helping improve DevArchitect AI. Contributions in English or Spanish are welcome.

## Before opening a pull request

1. Search existing issues and pull requests.
2. For substantial changes, open an issue describing the problem and proposed solution.
3. Keep changes focused and explain the motivation.
4. Update relevant English and Spanish documentation.
5. Add or update an evaluation case when changing Skill behavior.
6. Run `python scripts/validate_skill.py`.

## Contribution principles

- Do not add secrets, credentials, private keys, or real user data.
- Do not claim compatibility without testing the target host.
- Prefer vendor-neutral guidance unless a platform-specific section is clearly labeled.
- Never state that commands, builds, or tests succeeded unless they were actually run.
- Explain breaking changes in `CHANGELOG.md`.

## Pull request checklist

- [ ] Scope and rationale are clear.
- [ ] Documentation is updated in both languages where relevant.
- [ ] Evaluation cases cover changed behavior.
- [ ] Local validation passes.
- [ ] No secrets or unrelated files are included.
