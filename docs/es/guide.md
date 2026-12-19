# Guía de trabajo

[Inicio](../../README.md) · [English](../en/guide.md) · [Cuestionario](../questionnaire.md) · [Estudio](research.md)

## 1. Prepara lo que vayas a utilizar

| Función | Requisitos |
| --- | --- |
| Catálogo local, cuestionario y generación | Python 3.10+ con biblioteca estándar. En Windows sustituye `python3` por `py -3`. |
| Compilación y pruebas | JDK 21 con `javac`, plataforma Android 36 y Build Tools 35.0.0. Se incluyen Gradle 8.13 mediante Wrapper, Android Gradle Plugin 8.11.1 y Kotlin 2.2.10. |
| Verificación en dispositivo | Platform Tools, depuración USB autorizada o emulador de Android 7.0 (API 24) o superior. |
| Implementación automática | [Codex CLI](https://developers.openai.com/codex/cli/) autenticado. Comprueba `codex login status` y los permisos del entorno. |

Instala los paquetes con el [SDK Manager de Android Studio](https://developer.android.com/studio/intro/update#sdk-manager) o con [sdkmanager](https://developer.android.com/tools/sdkmanager). Configura `JAVA_HOME` con el directorio del JDK y `ANDROID_HOME` con el del SDK. Añade sus herramientas a `PATH`. Revisa las licencias que muestre el instalador.

```sh
sdkmanager "platforms;android-36" "build-tools;35.0.0" "platform-tools"
python3 tg.py doctor
```

La primera compilación descarga Gradle, dependencias de Google y Maven Central, y una imagen de Android 16 para Robolectric. Usa la [configuración de red de Gradle](https://docs.gradle.org/8.13/userguide/networking.html) del usuario si hay un proxy. Evita guardar credenciales en el repositorio. La plantilla usa el [conjunto de versiones compatible con AGP 8.11](https://developer.android.com/build/releases/agp-8-11-0-release-notes).

## 2. Elige cómo explicar el proyecto

- **Formulario visual.** Ejecuta `python3 tg.py studio`, abre `studio.html` y elige «Cuestionario». Guarda la descarga en la raíz del repositorio. El formulario no envía las respuestas por la red. Usa `--out otro.html` para crear otra copia.
- **Terminal.** Ejecuta `python3 tg.py ask --type app --lang es`. Pulsa Intro para aceptar cada supuesto. Para un juego cambia `app` por `game`.
- **Archivo.** Copia [game.json](../../examples/game.json) o [app.json](../../examples/app.json). Los campos obligatorios de un encargo completo son `type`, `lang`, `name`, `package` y `goal`. Añade claves del [cuestionario](../../catalog/questions.json) aplicables al tipo. Todos los valores son textos. Usa un identificador propio en minúsculas, con al menos dos segmentos, como `dev.estudio.orbita`.
- **Una instrucción.** Usa `--goal` en lugar de `--brief`. Las opciones explícitas sustituyen esos campos del archivo. Si faltan, se usan `game`, `es`, un nombre de muestra y `dev.example.demo`. Elige otro identificador antes de distribuir.

## 3. Genera, implementa y comprueba

| Comando | Resultado |
| --- | --- |
| `python3 tg.py new --brief brief.json --out out/demo` | Genera un proyecto independiente con Wrapper, fuentes, pruebas, `AGENTS.md`, `brief.json` y `PLAN.md`. Funciona sin el SDK. |
| `python3 tg.py run --brief brief.json --out out/base` | Verifica el entorno, genera la plantilla y ejecuta pruebas, Lint y compilación del APK de muestra. |
| `python3 tg.py run --brief brief.json --out out/producto --codex --bundle` | Pide a Codex que implemente el encargo y escriba `DELIVERY.md`. Comprueba el resultado y genera también un AAB. |
| `python3 tg.py check out/producto --bundle` | Repite las comprobaciones en el proyecto generado, sin volver a crearlo ni llamar a la IA. |

Cada creación necesita una carpeta nueva para conservar los cambios anteriores. Con `--codex` el proveedor configurado recibe contexto del proyecto y puede consumir cuota. Revisa las instrucciones antes de ejecutarlas. El agente usa `workspace-write`. Gradle se ejecuta en tu entorno con los permisos habituales del usuario. Trabaja con encargos y proyectos de confianza.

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

Instala únicamente en tu dispositivo de prueba. Si hay varios usa `adb -s SERIAL install -r ...`. Abre la app desde el lanzador. Consulta los informes en `app/build/reports/`. El AAB de `app/build/outputs/bundle/release/app-release.aab` queda sin firma en ambas plantillas. Para una publicación revisa [firma de aplicaciones](https://developer.android.com/studio/publish/app-signing), titularidad, privacidad, canal y permisos.

- **Juego.** Toca la casilla incorrecta y después el rombo. Comprueba que solo gana un punto. Pausa, espera, vuelve y comprueba el tiempo. Al finalizar inicia otra ronda y revisa el récord.
- **App.** Añade dos tareas, resta una y cierra la app. Al volver debe quedar una. Comprueba que el total no puede bajar de cero.
- **Ambos.** Prueba español e inglés, rotación, pantalla pequeña, fuente ampliada, modo avión y TalkBack. Registra modelo, versión, fallos y pruebas pendientes.

## 5. Diagnóstico rápido

| Síntoma | Siguiente comprobación |
| --- | --- |
| Falta el SDK o JDK | Comprueba `javac -version`, `JAVA_HOME`, `ANDROID_HOME` y la selección del JDK de Gradle de Android Studio. Robolectric para API 36 necesita Java 21. |
| No descarga dependencias | Comprueba acceso a Gradle, Google Maven y Maven Central. Prueba `./gradlew testDebugUnitTest --stacktrace`. Usa `--offline` solo cuando la caché esté completa. |
| Ya existe el destino | Usa `check` para verificar el proyecto actual o elige una nueva carpeta para `new` o `run`. |
| Hay APK pero la mecánica es la de ejemplo | Comprueba si usaste `--codex`, revisa el plan y el informe, y continúa en la misma carpeta. |
| Ha cambiado el Wrapper | Verifica la procedencia y la [suma oficial](https://gradle.org/release-checksums/). El verificador está preparado para el Wrapper 8.13 del generador. |
