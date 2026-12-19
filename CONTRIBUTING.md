# Contribuir · Contributing

## Español

1. Edita [projects.json](catalog/projects.json). Usa el identificador canónico de GitHub, la licencia SPDX detectada o `NOASSERTION`, la fecha de último envío y el estado de archivo. Describe un uso y una condición de elección en ambos idiomas. Evita duplicados. Conserva los archivos históricos solo si aportan contexto.
2. Regenera los dos catálogos y ejecuta las comprobaciones indicadas abajo. Al actualizar la muestra revisa los totales y fechas del estudio y de ambos README. Para cambiar el formulario edita [questions.json](catalog/questions.json) y prueba `game` y `app` en los dos idiomas.
3. Para cambios de plantilla genera los tres ejemplos en directorios nuevos y prueba los APK. Documenta cómo reproducir un fallo. Evita incluir claves, datos personales o recursos sin derechos comprobados.

## English

1. Edit [projects.json](catalog/projects.json). Use the canonical GitHub name, detected SPDX license or `NOASSERTION`, last push date and archive status. Describe a use case and a trade-off in both languages. Avoid duplicates. Keep historical archives only when they add context.
2. Regenerate both catalogs and run the checks below. When refreshing the sample, update the totals and dates in the study and both READMEs. To change the form, edit [questions.json](catalog/questions.json) and test `game` and `app` in both languages.
3. For starter changes, generate all three examples in new directories and test the APKs. Document how to reproduce any failure. Keep keys, personal data and assets with unclear rights out of the repository.

```sh
python3 tools/catalog.py
python3 tools/catalog.py --check
python3 -m unittest discover -s tests -v
python3 tg.py run --brief examples/game.json --out out/test-game --bundle
python3 tg.py run --brief examples/memory.json --out out/test-memory --bundle
python3 tg.py run --brief examples/app.json --out out/test-app --bundle
```

**ES** · `python3 tools/catalog.py --audit` consulta GitHub una vez por proyecto, sin modificar archivos. La cuota anónima puede agotarse antes de terminar. Revisa cambios de titular, licencia y archivo manualmente.

**EN** · `python3 tools/catalog.py --audit` queries GitHub once per project without writing files. Anonymous rate limits may interrupt it. Review ownership, license and archive changes manually.
