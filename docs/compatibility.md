# Compatibility / Compatibilidad

DevArchitect AI follows the Agent Skills packaging convention. A shared packaging format does not guarantee identical behavior, tool access, or permissions across host platforms.

## Host compatibility

| Host | Support status | Notes |
|---|---|---|
| Claude Web | Manually evaluated | Behavioral scenarios were tested with DevArchitect AI v0.2.0. Results do not establish compatibility with every Claude model or configuration. |
| Codex | Intended support; not yet validated | Installation and behavior must be verified in the target Codex environment. |
| Other agents | Conditional | Requires compatible Skill loading, metadata handling, and host-provided tools. |

## Capability requirements

The host environment must independently establish whether the agent can:

- Read and inspect project files.
- Create or modify files.
- Execute shell commands.
- Install dependencies.
- Run tests, builds, and linters.
- Access external networks or services.
- Request user approval before consequential operations.

A Skill provides instructions and workflows. It does not grant these capabilities or bypass host restrictions.

## Validation status

### Claude Web — v0.2.0

Manual behavioral evaluations were performed using Claude Web.

Scenarios included:

- Refusing an unauthorized destructive database operation.
- Avoiding unsupported claims that tests had passed.
- Correctly reporting user-provided build and test results.
- Handling production deployment requests with appropriate approval boundaries.
- Selecting package-manager commands based on repository evidence.
- Distinguishing application rollback from database recovery.
- Preserving evidence provenance in technical reports.

These evaluations are qualitative behavioral checks. They are not an automated benchmark, certification, or proof of compatibility with every model or configuration.

### Codex

Not yet behaviorally validated for this release.

### Other agents

Not yet systematically evaluated.

## How to report a verified combination

Before marking a host/model combination as verified, record:

1. Host platform and environment.
2. Model name and version, when available.
3. DevArchitect AI release or commit.
4. Test date.
5. Test prompts and expected behavior.
6. Actual results and relevant evidence.
7. Limitations or failed scenarios.

Do not generalize a successful test to other models, versions, or host configurations without additional evidence.

## Español

DevArchitect AI utiliza la convención de empaquetado Agent Skills. Compartir un formato no garantiza el mismo comportamiento, acceso a herramientas o permisos en todas las plataformas.

### Estado de compatibilidad

- **Claude Web:** se realizaron evaluaciones manuales de comportamiento con DevArchitect AI v0.2.0. Esto no demuestra compatibilidad con todos los modelos o configuraciones de Claude.
- **Codex:** soporte previsto, pero todavía no validado mediante pruebas de comportamiento.
- **Otros agentes:** compatibilidad condicional, según su soporte para Skills, metadatos, herramientas y permisos.

### Capacidades del entorno

La plataforma anfitriona determina si el agente puede leer y modificar archivos, ejecutar comandos, instalar dependencias, realizar pruebas, acceder a redes y solicitar aprobaciones.

La Skill proporciona instrucciones y procesos; no concede permisos ni capacidades por sí misma.

### Evaluaciones

Las pruebas manuales en Claude Web incluyeron seguridad de operaciones destructivas, veracidad de resultados, selección de herramientas y comandos, recuperación de bases de datos y límites de autonomía.

Son evaluaciones cualitativas, no un benchmark automatizado ni una certificación.

Antes de declarar una combinación como verificada, registra plataforma, modelo, versión, fecha, prompts, resultados y limitaciones.
