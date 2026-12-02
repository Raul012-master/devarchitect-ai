# Compatibility / Compatibilidad

DevArchitect AI uses the open Agent Skills packaging convention. A shared format does not guarantee identical behavior in every host.

| Host | Intended support | What to verify |
|---|---|---|
| Claude | Custom Skill / Agent Skills | Plan, workspace settings, ZIP structure, available tools |
| Codex | Agent Skills | Supported installation path, enablement, filesystem and command permissions |
| Other agents | Conditional | Whether the host supports the format and its metadata conventions |

## Host capability checks

Before performing work, the agent should establish whether it can:
- Read project files.
- Write or edit files.
- Run shell commands.
- Execute tests and inspect their output.
- Access the network or external services.
- Request approval for sensitive operations.

If a capability is unavailable, the agent must provide instructions or a patch instead of pretending the action was completed.

## Español

La convención Agent Skills permite compartir el paquete, pero no garantiza el mismo comportamiento en todos los agentes.

Antes de trabajar, el agente debe comprobar si puede leer y modificar archivos, ejecutar comandos y pruebas, acceder a la red y solicitar autorización. Si una capacidad no está disponible, debe explicarlo y ofrecer instrucciones o cambios propuestos, sin fingir que realizó la operación.
