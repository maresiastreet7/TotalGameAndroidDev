# Seguridad · Security

## Español

- **Creador local.** Mantén el servidor en `127.0.0.1`, evita exponerlo mediante túneles y ciérralo al terminar. Usa una carpeta nueva. Revisa los datos del proyecto, las instrucciones y los scripts de Gradle antes de usarlos. Gradle puede ejecutar código del proyecto.
- **IA opcional.** Omite ambos indicadores para trabajar sin agente. `--codex` usa `workspace-write` y `--claude` limita las herramientas de edición y lectura de archivos. El creador ejecuta Gradle fuera del agente. El proveedor de IA puede recibir contenido del proyecto. Mantén claves, tokens, almacenes de claves y datos privados fuera del proyecto y de las instrucciones.
- **Descargas.** Descarga el archivo y `SHA256SUMS` de la misma versión en GitHub Releases de este repositorio. En Linux, ejecuta `sha256sum game-debug.apk` con el nombre del archivo elegido. Compara el resultado completo con la línea correspondiente. Si difieren, descarta el archivo. La suma comprueba la integridad y por sí sola no acredita el origen.
- **Pruebas.** Usa los APK de depuración en un emulador o dispositivo de prueba. Los AAB están sin firmar. No se incluye ninguna clave de producción. Para compilar desde el código fuente, revisa la versión etiquetada y ejecuta el comando de abajo desde la raíz con el [entorno preparado](README.md).
- **Informes.** Para fallos comunes, abre una incidencia con la versión, pasos mínimos y registros sin datos sensibles. Para vulnerabilidades, usa el canal privado de GitHub si está habilitado. Si no lo está, solicita un canal privado sin publicar detalles del fallo.

## English

- **Local creator.** Keep the server on `127.0.0.1`, avoid exposing it through tunnels and stop it when finished. Use a fresh directory. Review project data, instructions and Gradle scripts before use. Gradle can execute project code.
- **Optional AI.** Omit both flags to work without an agent. `--codex` uses `workspace-write` and `--claude` restricts file reading and editing tools. The creator runs Gradle outside the agent. The AI provider may receive project content. Keep keys, tokens, keystores and private data out of project files and prompts.
- **Downloads.** Get the file and `SHA256SUMS` from the same release on this repository’s GitHub Releases page. On Linux, run `sha256sum game-debug.apk` using your chosen filename. Compare the full result with the matching entry. Discard the file if they differ. A checksum verifies integrity and cannot establish origin on its own.
- **Testing.** Use debug APKs on an emulator or test device. AABs are unsigned. No production key is included. To build from source, review the tagged source and run the command below from the repository root after [setting up the environment](README.en.md).
- **Reports.** For ordinary bugs, open an issue with the version, minimal reproduction steps and redacted logs. For vulnerabilities, use GitHub’s private reporting feature if enabled. Otherwise, request a private channel without disclosing vulnerability details.

## Compilar desde el código fuente · Build from source

```sh
python3 tg.py run --brief examples/game.json --out out/security-test --bundle
```
