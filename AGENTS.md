# TotalGameAndroidDev

## Español

- Para un nuevo juego o app, revisa [el cuestionario](docs/questionnaire.md) y completa los campos que puedas deducir. Pregunta en bloque solo por decisiones importantes pendientes. Usa `python3 tg.py new --brief brief.json --out out/proyecto` y sigue el `AGENTS.md` del proyecto generado. Si ya hay un proyecto, trabaja en su carpeta y conserva sus cambios.
- Cuando ya eres el agente que implementa el producto, usa `new` y después `check`. Los modos `--codex` y `--claude` sirven para iniciar el agente desde una terminal. No los invoques recursivamente.
- Para mantener este repositorio, consulta [CONTRIBUTING.md](CONTRIBUTING.md). Mantén español e inglés en paralelo y ejecuta `python3 tools/catalog.py --check` y `python3 -m unittest discover -s tests -v`. Prueba los tres ejemplos si cambia el generador o una plantilla.

## English

- For a new game or app, read [the questionnaire](docs/questionnaire.md) and infer answers where possible. Bundle important unresolved decisions in one message. Use `python3 tg.py new --brief brief.json --out out/project` and follow the resulting project's `AGENTS.md`. For an existing project, work in its directory and preserve edits.
- If you are already implementing the product as the agent, use `new` followed by `check`. The `--codex` and `--claude` options launch an agent from the terminal. Avoid recursive invocation.
- To maintain this toolkit, see [CONTRIBUTING.md](CONTRIBUTING.md). Keep English and Spanish aligned. Run `python3 tools/catalog.py --check` and `python3 -m unittest discover -s tests -v`. Test all three examples when the generator or a starter changes.
