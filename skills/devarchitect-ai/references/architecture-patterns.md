# Architecture Patterns

Choose the least complex pattern that satisfies the requirements.

## Common options
- Modular monolith: strong default for many early products.
- Layered architecture: clear separation of presentation, application, domain, and infrastructure.
- Clean/ports-and-adapters: useful when domain logic must remain independent of frameworks.
- Event-driven components: use when asynchronous workflows or decoupling justify the operational complexity.
- Microservices: reserve for independently deployable domains with real scaling or ownership needs.

For every recommendation, state why it fits, what it costs, and what signal would justify changing it.
