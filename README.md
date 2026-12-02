# DevArchitect AI

**An adaptive, open-source software engineering Skill for AI agents.**

DevArchitect AI helps developers turn ideas into maintainable Full Stack Web applications through requirements analysis, architecture design, implementation planning, code review, testing strategy, and technical documentation.

**Una Skill de ingeniería de software adaptable y de código abierto para agentes de IA.**

DevArchitect AI ayuda a transformar ideas en aplicaciones web Full Stack mantenibles mediante análisis de requisitos, diseño de arquitectura, planificación, revisión de código, estrategia de pruebas y documentación técnica.

## Status / Estado

- Version: `0.1.0`
- Stage: initial core / núcleo inicial
- License: MIT
- Primary scope: Full Stack Web
- Languages: English and Spanish

> Compatibility note: Agent Skills provides a shared packaging format, not identical capabilities across agents. File access, shell execution, network access, and approval flows depend on each host. See [compatibility](docs/compatibility.md).

## What it does / Qué hace

1. Analyzes requirements and identifies ambiguity.
2. Recommends a proportionate architecture and explains trade-offs.
3. Plans incremental implementation.
4. Helps implement within the requested scope and existing conventions.
5. Reviews code for correctness, maintainability, security, and performance.
6. Designs tests and reports only tests actually executed.
7. Produces useful technical documentation.

## Repository layout

```text
skills/devarchitect-ai/   # Portable Skill
docs/                     # Bilingual project documentation
evals/                    # Behavioral evaluation cases
examples/                 # Example requests and expected outcomes
scripts/                  # Local validation utilities
```

## Installation

### Claude
Upload a ZIP containing the `skills/devarchitect-ai/` directory as a custom Skill, if custom Skills are supported by your Claude plan and workspace settings.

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

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), open an issue for substantial changes, and include evaluation cases when changing behavior.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Español

Consulta [docs/installation.md](docs/installation.md) para la guía de instalación en español. Las contribuciones pueden presentarse en inglés o español.

## License

MIT. See [LICENSE](LICENSE).
