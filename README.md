# DevArchitect AI

**An adaptive, open-source software engineering Skill for AI agents.**

DevArchitect AI helps developers turn ideas into maintainable Full Stack Web applications through requirements analysis, architecture design, implementation planning, code review, security review, testing, and technical documentation.

**Una Skill de ingeniería de software adaptable y de código abierto para agentes de IA.**

DevArchitect AI ayuda a transformar ideas en aplicaciones web Full Stack mantenibles mediante análisis de requisitos, diseño de arquitectura, planificación, revisión de código, seguridad, pruebas y documentación técnica.

## Status / Estado

- Version: `0.2.0` (development branch; not yet released)
- License: MIT
- Primary scope: Full Stack Web
- Languages: English and Spanish

> Compatibility note: Agent Skills provides a shared packaging format, not identical capabilities across agents. File access, shell execution, network access, and approval flows depend on each host. See [compatibility](docs/compatibility.md).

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

The Skill defines four operating levels: Analysis, Preparation, Implementation, and Operations. It never assumes that installation grants tools or permissions. Explicit approval is required before destructive, production, publishing, or other consequential actions.

See [autonomy and permissions](docs/autonomy-and-permissions.md).

## Repository layout

```text
skills/devarchitect-ai/   # Portable Skill
docs/                     # Project documentation
evals/                    # Behavioral evaluation cases
examples/                 # Example requests and expected outcomes
scripts/                  # Local validation utilities
```

## Installation

### Claude
Create a ZIP containing the `skills/devarchitect-ai/` directory as the archive root, with `SKILL.md` directly inside `devarchitect-ai/`. Upload it as a custom Skill if supported by your plan and workspace settings.

### Codex
Install the Skill in the supported Skills location for your Codex environment. Follow the current Codex documentation for the exact location and enablement steps.

### Other agents
Use the `skills/devarchitect-ai/` directory where the host supports the Agent Skills format. Verify host-specific requirements before assuming compatibility.

## Local validation

Requires Python 3.9+.

```bash
python scripts/validate_skill.py
```

This checks required frontmatter fields and basic package structure. It does not prove that an AI agent will invoke or follow the Skill correctly.

## Evaluation

See `evals/test-cases.json` and `evals/evaluation-rubric.md`. Evaluation requires recording the host, model, version, prompt, output, and evidence-backed scores. A small test set is not a certification.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), open an issue for substantial changes, and include evaluation cases when changing Skill behavior.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Español

Consulta [docs/installation.md](docs/installation.md) para la guía de instalación. Las contribuciones pueden presentarse en inglés o español.

## License

MIT. See [LICENSE](LICENSE).
