# Guía de trabajo

[Inicio](../../README.md) · [English](../en/guide.md) · [Cuestionario](../questionnaire.md) · [Estudio](research.md)

## 1. Prepara lo que vayas a utilizar

| Función | Requisitos |
| --- | --- |
| Catálogo local, cuestionario y generación | Python 3.10+ con biblioteca estándar. En Windows sustituye `python3` por `py -3`. |
| Compilación y pruebas | JDK 21 con `javac`, plataforma Android 36 y Build Tools 35.0.0. Se incluyen Gradle 8.13 mediante Wrapper, Android Gradle Plugin 8.11.1 y Kotlin 2.2.10. |
| Verificación en dispositivo | Platform Tools, depuración USB autorizada o emulador de Android 7.0 (API 24) o superior. |
| Codex (opcional) | Instala [Codex CLI](https://developers.openai.com/codex/cli/). En la terminal, ejecuta `codex login` y comprueba la sesión con `codex login status`. |
| Claude (opcional) | Instala [Claude Code](https://code.claude.com/docs/es/setup) y comprueba la versión con `claude --version`. Esta integración requiere la versión 2.1.248 o posterior. En la terminal, ejecuta [`claude auth login` y `claude auth status`](https://code.claude.com/docs/es/cli-reference). |

Instala los paquetes con el [SDK Manager de Android Studio](https://developer.android.com/studio/intro/update#sdk-manager) o con [sdkmanager](https://developer.android.com/tools/sdkmanager). Configura `JAVA_HOME` con el directorio del JDK y `ANDROID_HOME` con el del SDK. Añade sus herramientas a `PATH`. Revisa las licencias que muestre el instalador.

```sh
sdkmanager "platforms;android-36" "build-tools;35.0.0" "platform-tools"
python3 tg.py doctor
```

La primera compilación descarga Gradle, dependencias de Google y Maven Central, y una imagen de Android 16 para Robolectric. Usa la [configuración de red de Gradle](https://docs.gradle.org/8.13/userguide/networking.html) del usuario si hay un proxy. Evita guardar credenciales en el repositorio. La plantilla usa el [conjunto de versiones compatible con AGP 8.11](https://developer.android.com/build/releases/agp-8-11-0-release-notes).

## 2. Elige cómo explicar el proyecto

- **Diseñador local.** Ejecuta `python3 tg.py designer` y abre la dirección local en el navegador. Mantén la terminal abierta mientras trabajas. Detén el servidor con Ctrl+C.
- **Formulario sin conexión.** Ejecuta `python3 tg.py studio`, abre `studio.html` y elige «Cuestionario». Guarda la descarga en la raíz del repositorio. El formulario no envía las respuestas por la red. Usa `--out otro.html` para crear otra copia.
- **Terminal.** Ejecuta `python3 tg.py ask --type app --lang es`. Pulsa Intro para aceptar cada supuesto. Para un juego cambia `app` por `game`.
- **Archivo.** Copia [game.json](../../examples/game.json) o [app.json](../../examples/app.json). Los campos obligatorios de un encargo completo son `type`, `lang`, `name`, `package` y `goal`. Añade claves del [cuestionario](../../catalog/questions.json) aplicables al tipo. Todos los valores son textos. Usa un identificador propio en minúsculas, con al menos dos segmentos, como `dev.estudio.orbita`.
- **Juego de memoria.** Parte de [memory.json](../../examples/memory.json). La combinación de `"type": "game"` y `"preset": "memory"` selecciona un juego en el que se repite una secuencia de destellos incluso sin un proveedor de IA.
- **Una instrucción.** Usa `--goal` en lugar de `--brief`. Las opciones explícitas sustituyen esos campos del archivo. Si faltan, se usan `game`, `es`, un nombre de muestra y `dev.example.demo`. Elige otro identificador antes de distribuir.

## 3. Genera, implementa y comprueba

| Comando | Resultado |
| --- | --- |
| `python3 tg.py new --brief brief.json --out out/demo` | Genera un proyecto independiente con Wrapper, fuentes, pruebas, `AGENTS.md`, `brief.json` y `PLAN.md`. Funciona sin el SDK. |
| `python3 tg.py run --brief brief.json --out out/base` | Verifica el entorno, genera la plantilla y ejecuta pruebas, Lint y compilación del APK de muestra. |
| `python3 tg.py run --brief brief.json --out out/producto --codex --bundle` | Pide a Codex que implemente el encargo y escriba `DELIVERY.md`. Comprueba el resultado y genera también un AAB. |
| `python3 tg.py run --brief brief.json --out out/claude --claude --bundle` | Pide a Claude Code que implemente el encargo y escriba `DELIVERY.md`. A continuación, la herramienta verifica el proyecto y genera el APK y el AAB. |
| `python3 tg.py check out/producto --bundle` | Repite las comprobaciones en el proyecto generado, sin volver a crearlo ni llamar a la IA. |

Usa una carpeta nueva para cada proyecto. Para automatizar la implementación, elige entre `--codex` y `--claude`. Las opciones son mutuamente excluyentes. Ambos proveedores reciben contexto del proyecto al usarlos y pueden cobrar por el uso o consumir cuota. Revisa el encargo y las instrucciones antes de empezar.

Codex usa `workspace-write`. La integración con Claude Code limita al agente a herramientas de archivos sin acceso a la terminal. La herramienta ejecuta Gradle por separado con tus permisos de usuario para probar y compilar el proyecto. Usa solo encargos y proyectos de confianza.

Si falla Gradle tras la implementación, la herramienta guarda el primer registro en `build/tg-check.log`, pide una corrección y repite la verificación una vez. Si sigue fallando, conserva la carpeta y devuelve un código de error. Los fallos de instalación, autenticación o informe ausente se comunican directamente. Una compilación correcta no demuestra por sí sola el cumplimiento del encargo.

**Otro asistente o reanudación.** Abre la carpeta generada y entrega este texto al agente que tenga acceso a sus archivos.

> Lee AGENTS.md y PLAN.md. Implementa el objetivo por recorridos completos y sustituye los ejemplos que sobren. Comprueba los criterios, repara fallos y registra en DELIVERY.md los resultados reales, decisiones pendientes y limitaciones. No distribuyas ni uses claves de producción.

## 4. Prueba la entrega

Entra en la carpeta generada. En Windows ejecuta `gradlew.bat` en lugar de `./gradlew`.

```sh
./gradlew testDebugUnitTest lintDebug assembleDebug bundleRelease
adb devices
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Instala únicamente en tu dispositivo de prueba. Si hay varios usa `adb -s SERIAL install -r ...`. Abre la app desde el lanzador. Consulta los informes en `app/build/reports/`. El AAB de `app/build/outputs/bundle/release/app-release.aab` queda sin firma en todas las plantillas. Para una publicación revisa [firma de aplicaciones](https://developer.android.com/studio/publish/app-signing), titularidad, privacidad, canal y permisos.

- **Juego de reflejos.** Toca la casilla incorrecta y después el rombo. Comprueba que solo gana un punto. Pausa, espera, vuelve y comprueba el tiempo. Al finalizar inicia otra ronda y revisa el récord.
- **Memoria.** Repite en orden los botones que se iluminan. Comprueba que se añade un destello tras cada ronda superada. Pausa y reanuda la partida, equivócate y verifica que se conserva el récord al volver a jugar.
- **App.** Añade dos tareas, resta una y cierra la app. Al volver debe quedar una. Comprueba que el total no puede bajar de cero.
- **Todos los proyectos.** Prueba español e inglés, rotación, pantalla pequeña, fuente ampliada, modo avión y TalkBack. Registra modelo, versión, fallos y pruebas pendientes.

## 5. Diagnóstico rápido

| Síntoma | Siguiente comprobación |
| --- | --- |
| Falta el SDK o JDK | Comprueba `javac -version`, `JAVA_HOME`, `ANDROID_HOME` y la selección del JDK de Gradle de Android Studio. Robolectric para API 36 necesita Java 21. |
| No descarga dependencias | Comprueba acceso a Gradle, Google Maven y Maven Central. Prueba `./gradlew testDebugUnitTest --stacktrace`. Usa `--offline` solo cuando la caché esté completa. |
| Ya existe el destino | Usa `check` para verificar el proyecto actual o elige una nueva carpeta para `new` o `run`. |
| Hay APK pero la mecánica es la de ejemplo | Comprueba si usaste `--codex` o `--claude`, revisa el plan y el informe, y continúa en la misma carpeta. |
| Ha cambiado el Wrapper | Verifica la procedencia y la [suma oficial](https://gradle.org/release-checksums/). El verificador está preparado para el Wrapper 8.13 del generador. |
