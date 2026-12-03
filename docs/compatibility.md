# Compatibility / Compatibilidad

DevArchitect AI uses the Agent Skills packaging convention. A shared format does not guarantee identical behavior in every host.

| Host | Intended support | Verify before relying on it |
|---|---|---|
| Claude | Custom Skill / Agent Skills | Plan and workspace settings, ZIP structure, available tools and permissions |
| Codex | Agent Skills | Supported installation path, enablement, filesystem and command permissions |
| Other agents | Conditional | Format support, metadata conventions, tool availability and permission model |

## Capability matrix

The host must establish independently whether it can read files, write files, run shell commands, execute tests, access networks, and request approval. A Skill cannot grant these capabilities.

## Validation status

This repository documents intended compatibility. It does not claim that every release has been behaviorally tested on every host/model combination. Record actual host, model, version, date, test prompts, and results before marking a combination as verified.

## Español

La convención Agent Skills facilita compartir el paquete, pero no garantiza el mismo comportamiento en todos los agentes. Comprueba las rutas de instalación, permisos, acceso a archivos y terminal, ejecución de pruebas y flujos de aprobación de cada anfitrión.

La compatibilidad documentada es una intención hasta que se pruebe. Registra agente, modelo, versión, fecha, prompts y resultados antes de marcar una combinación como verificada.
