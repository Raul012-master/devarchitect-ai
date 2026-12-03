# DevArchitect AI

**An adaptive, open-source software engineering Skill for AI agents.**

DevArchitect AI helps developers build maintainable Full Stack Web applications through requirements analysis, architecture design, implementation planning, code review, security review, testing, and technical documentation.

**Una Skill de ingeniería de software adaptable y de código abierto para agentes de IA.**

DevArchitect AI ayuda a desarrollar aplicaciones web Full Stack mantenibles mediante análisis de requisitos, diseño de arquitectura, planificación, revisión de código, seguridad, pruebas y documentación técnica.

## Project status / Estado del proyecto

- **Current version:** `0.2.0`
- **Release status:** Published
- **License:** MIT
- **Primary scope:** Full Stack Web
- **Documentation:** English and Spanish

[View v0.2.0 Release](https://github.com/Raul012-master/devarchitect-ai/releases/tag/v0.2.0)

Compatibility note: Agent Skills provides a shared packaging format, not identical capabilities across AI agents. File access, shell execution, network access, and approval flows depend on each host. See [Compatibility](docs/compatibility.md).

## What it does / Qué hace

1. Analyzes requirements and identifies ambiguity.
2. Inspects available project files before making project-specific claims.
3. Recommends proportionate architecture and explains trade-offs.
4. Plans incremental implementation.
5. Helps implement within the requested scope and existing conventions.
6. Reviews code for correctness, maintainability, security, and performance.
7. Designs tests and reports only checks actually executed.
8. Produces technical documentation and architecture decision records.

## Controlled autonomy

The Skill defines four operating levels:

- **Analysis:** inspect and understand without modifying files.
- **Preparation:** plan changes without applying them.
- **Implementation:** modify project files and run authorized checks.
- **Operations:** handle deployment and consequential operations only with explicit approval.

Installing the Skill does not grant tools or permissions. Destructive, production, publishing, and other consequential actions require appropriate authorization.

See [Autonomy and Permissions](docs/autonomy-and-permissions.md).

## Repository structure

```text
skills/devarchitect-ai/   # Portable Skill package
docs/                     # Project documentation
evals/                    # Behavioral evaluation cases
examples/                 # Example requests
scripts/                  # Validation utilities
```

## Installation

The portable Skill is located at `skills/devarchitect-ai/`.

1. Check that your AI agent supports Agent Skills or compatible custom Skill imports.
2. Follow the host platform's current installation instructions.
3. If the host requires a ZIP, compress the `devarchitect-ai` folder itself so `SKILL.md` is directly inside that folder.
4. Enable the Skill if the host requires it.
5. Start a new conversation and test it on a small project.
6. Verify that its behavior matches the available tools and permissions.

For detailed instructions, see [Installation Guide](docs/installation.md).

## Local validation

Requires Python 3.9 or later.

```bash
python scripts/validate_skill.py
```

This validator checks basic package structure and frontmatter. It does not prove that an AI agent will invoke or follow the Skill correctly.

## Evaluation

See:

- `evals/test-cases.json`
- `evals/additional-quality-cases.json`
- `evals/evaluation-rubric.md`

Evaluation results should identify the host, model, version, prompt, output, and evidence supporting each score. Manual evaluations are not an automated benchmark or certification.

## Contributing

Contributions in English or Spanish are welcome.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For substantial changes, open an issue first and include evaluation cases when changing Skill behavior.

## Security

Please report security vulnerabilities privately. See [SECURITY.md](SECURITY.md).

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Español

DevArchitect AI es una Skill abierta para ayudar a desarrolladores a analizar, diseñar, construir y revisar aplicaciones de software.

Consulta la [guía de instalación](docs/installation.md) y las instrucciones para [contribuir](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
