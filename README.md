<p align="center"><img src="docs/images/banner.svg" width="100%" alt="TotalGame Android Dev · Kotlin · SDK 36 · ES + EN"></p>
<p align="center"><b>Español</b> · <a href="README.en.md">English</a>　 /　 <a href="https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest">Descargas</a> · <a href="docs/es/tutorials.md">Tutoriales</a> · <a href="docs/es/guide.md">Instalación</a> · <a href="docs/es/catalog.md">Catálogo</a> · <a href="LICENSE">MIT</a></p>

# TotalGameAndroidDev

Crea juegos y aplicaciones Android desde el navegador de tu ordenador. Prueba las tres plantillas, describe tu idea y elige **Claude Code**, **Codex** o **Sin IA**. Descarga el proyecto para Android Studio y, si tienes el SDK, genera un APK de prueba y un AAB sin firma.

[**Descarga la demo interactiva**](https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest/download/demo.html) y abre el archivo HTML en tu navegador. Puedes jugar y guardar un encargo `brief.json` sin instalar herramientas ni iniciar sesión.

![Diseñador local con las tres plantillas, opciones de IA y una partida de Lumen Relay](docs/images/designer-es.png)

## Inicia el diseñador

Descarga y extrae el [ZIP de la última versión](https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest) o clona el repositorio. Con Python 3.10 o posterior, ejecuta el siguiente comando desde la carpeta que contiene `tg.py`. En Windows puedes sustituir `python3` por `py -3`.

```sh
python3 tg.py designer
```

1. Abre `http://127.0.0.1:8765/` en el mismo ordenador. Conserva la terminal abierta. Para detener el servidor usa Ctrl+C.
2. Elige una plantilla o importa tu JSON. Escribe el nombre, el identificador de Android y el objetivo. Ajusta el [cuestionario](docs/questionnaire.md) para especificar controles, dificultad, privacidad y criterios de aceptación.
3. Selecciona la forma de creación y los archivos de salida. Pulsa **Crear proyecto**. En **Mis proyectos** puedes consultar el registro, cancelar una ejecución y descargar los resultados. El trabajo se guarda en `out/designer/`.
4. Prueba el APK en un dispositivo o emulador. La vista del navegador reproduce la plantilla inicial. Los cambios de la IA se verifican en el proyecto generado.

| Modo | Qué hace | Qué necesitas |
| --- | --- | --- |
| Sin IA | Personaliza el nombre y el identificador de la plantilla y guarda la idea en `PLAN.md`. | Python para exportar código. |
| Claude Code | Edita los archivos del proyecto y redacta `DELIVERY.md`. El generador ejecuta Gradle por separado. | [Claude Code](https://code.claude.com/docs/es/setup) 2.1.248 o posterior y `claude auth login`. |
| Codex | Implementa tu idea dentro del proyecto y redacta `DELIVERY.md`. | [Codex CLI](https://developers.openai.com/codex/cli/) y `codex login`. |

El diseñador usa las sesiones de la terminal. **No pegues claves en el formulario.** El proveedor elegido recibe contexto de tu proyecto y puede cobrar por uso. Usa encargos de confianza. [Seguridad y privacidad](SECURITY.md).

## Prueba un ejemplo

| Plantilla | Qué puedes hacer | Encargo |
| --- | --- | --- |
| Lumen Relay | Toca el rombo iluminado tantas veces como puedas en 20 segundos. | [game.json](examples/game.json) |
| Echo Tiles | Memoriza los destellos y repite una secuencia cada vez más larga. | [memory.json](examples/memory.json) |
| Pocket Tally | Cuenta tareas y deshaz errores sin perder el total al salir. | [app.json](examples/app.json) |

Para compilar instala [JDK 21, SDK 36 y Build Tools 35.0.0](docs/es/guide.md). Gradle Wrapper viene incluido. El primer arranque descarga dependencias.

```sh
python3 tg.py doctor
python3 tg.py run --brief examples/memory.json --out out/echo --bundle
```

El APK queda en `out/echo/app/build/outputs/apk/debug/app-debug.apk`. Para volver a comprobar el proyecto ejecuta `python3 tg.py check out/echo --bundle`. Usa directorios nuevos al generar para conservar los anteriores.

## Automatiza una idea con IA

```sh
python3 tg.py run --preset memory --name "Pulso" --package dev.example.pulso --goal "Añade tres niveles de velocidad que pueda elegir antes de jugar. Mantén un récord por nivel." --out out/pulso --claude --bundle
```

Puedes sustituir `--claude` por `--codex`. Si solo necesitas código, usa `new` en lugar de `run` y omite `--bundle`. Con `run`, el generador ejecuta pruebas, Lint y compilación. Si falla Gradle tras la intervención del agente, solicita una corrección y repite la verificación una vez. Revisa los cambios y el informe de entrega.

[**Tutoriales**](docs/es/tutorials.md) · [Configurar y resolver fallos](docs/es/guide.md) · [Elegir motor](docs/es/research.md) · [Catálogo descargable](https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest/download/studio.html)

## 200 repositorios en 20 categorías

[Arquitectura](docs/es/catalog.md#s01) · [Motores](docs/es/catalog.md#s02) · [Interfaz](docs/es/catalog.md#s03) · [Datos](docs/es/catalog.md#s04) · [Red](docs/es/catalog.md#s05) · [Gráficos y física](docs/es/catalog.md#s06) · [Audio y vídeo](docs/es/catalog.md#s07) · [Pruebas](docs/es/catalog.md#s08) · [Gradle](docs/es/catalog.md#s09) · [Distribución](docs/es/catalog.md#s10)

[Rendimiento](docs/es/catalog.md#s11) · [Multijugador y pagos](docs/es/catalog.md#s12) · [Arte y niveles](docs/es/catalog.md#s13) · [Kotlin](docs/es/catalog.md#s14) · [Identidad](docs/es/catalog.md#s15) · [Dispositivos](docs/es/catalog.md#s16) · [IA local](docs/es/catalog.md#s17) · [Herramientas](docs/es/catalog.md#s18) · [Agentes](docs/es/catalog.md#s19) · [Juegos publicados](docs/es/catalog.md#s20)

Cada entrada explica para qué sirve el proyecto y qué comprobar antes de elegirlo. Los enlaces externos conservan sus propias licencias. La plantilla funciona sin instalar los 200 proyectos. [Método y límites](docs/es/research.md) · [Contribuir](CONTRIBUTING.md) · [Avisos de terceros](THIRD_PARTY.md)
