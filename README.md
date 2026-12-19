<p align="center"><img src="docs/images/banner.svg" width="100%" alt="TotalGame Android Dev • Kotlin • SDK 36 • ES + EN"></p>

<p align="center"><b>Español</b> · <a href="README.en.md">English</a>　 /　 <a href="docs/es/catalog.md">Catálogo</a> · <a href="docs/es/guide.md">Guía</a> · <a href="docs/es/research.md">Estudio</a> · <a href="docs/questionnaire.md">Cuestionario</a></p>

# TotalGameAndroidDev

Convierte una idea en un proyecto Android que puedes abrir en Android Studio. Elige un juego o una app, define qué debe suceder y comprueba el resultado con pruebas, Lint y un APK. Si quieres que un agente implemente tu idea, activa la integración con Codex CLI.

**200 repositorios públicos** · **20 categorías** · **2 plantillas Kotlin** · **Español e inglés**

## Empieza por aquí

| Quieres… | Primer paso |
| --- | --- |
| Explorar motores, bibliotecas y herramientas | Abre el [catálogo comentado](docs/es/catalog.md) o busca con `python3 tg.py search "física"`. |
| Preparar tu idea sin instalar Android Studio | Ejecuta `python3 tg.py studio` y abre el archivo local `studio.html`. Filtra repositorios y descarga tu `brief.json`. |
| Probar un juego en Android | Compila **Lumen Relay**. Toca el rombo iluminado tantas veces como puedas en 20 segundos. |
| Crear una app sencilla | Compila **Pocket Tally**. Cuenta tareas, deshaz errores y conserva el total sin conexión. |
| Elegir entre Kotlin, Godot, libGDX y C++ | Consulta las [rutas de desarrollo](docs/es/research.md). |

## De la idea al APK

Con Python 3.10 o posterior puedes usar el catálogo, el cuestionario y el generador. Para compilar necesitas [JDK 21 y Android SDK 36](docs/es/guide.md). El proyecto incluye Gradle Wrapper.

```sh
git clone https://github.com/maresiastreet7/TotalGameAndroidDev.git
cd TotalGameAndroidDev
python3 tg.py doctor
python3 tg.py run --brief examples/game.json --out out/lumen
python3 tg.py run --brief examples/app.json --out out/tally
```

El APK del juego queda en `out/lumen/app/build/outputs/apk/debug/app-debug.apk`. Añade `--bundle` al crear el proyecto para generar también el AAB sin firma. Usa una carpeta nueva en cada creación. Para repetir las comprobaciones ejecuta `python3 tg.py check out/lumen`.

## Dale instrucciones a la IA

Con [Codex CLI](https://developers.openai.com/codex/cli/) instalado y autenticado puedes dar una instrucción directa.

```sh
python3 tg.py run --type game --name "Pulso" --package dev.example.pulso --goal "Crea un juego de memoria con cuatro luces. Amplía la secuencia al acertar, guarda el récord y permite repetir al perder." --out out/pulso --codex
```

Para especificar controles, público, privacidad, dificultad o pruebas de aceptación, usa el [cuestionario](docs/questionnaire.md) antes de generar.

```sh
python3 tg.py ask --type game --lang es --out brief.json
python3 tg.py run --brief brief.json --out out/mi-juego --codex --bundle
```

El agente recibe un plan con supuestos identificados. Después de implementar, el comando ejecuta las comprobaciones y permite un intento de reparación si Gradle falla. Revisa `DELIVERY.md` y prueba el juego en tu dispositivo. **Sin `--codex` se compila la plantilla de ejemplo** con tu nombre, identificador y plan. También puedes usar [otro asistente](docs/es/guide.md).

## Explora por tarea

[Arquitectura](docs/es/catalog.md#s01) · [Motores](docs/es/catalog.md#s02) · [Interfaz](docs/es/catalog.md#s03) · [Datos](docs/es/catalog.md#s04) · [Red](docs/es/catalog.md#s05) · [Gráficos y física](docs/es/catalog.md#s06) · [Audio y vídeo](docs/es/catalog.md#s07) · [Pruebas](docs/es/catalog.md#s08) · [Gradle](docs/es/catalog.md#s09) · [Distribución](docs/es/catalog.md#s10)

[Rendimiento](docs/es/catalog.md#s11) · [Multijugador y pagos](docs/es/catalog.md#s12) · [Arte y niveles](docs/es/catalog.md#s13) · [Kotlin](docs/es/catalog.md#s14) · [Identidad](docs/es/catalog.md#s15) · [Dispositivos](docs/es/catalog.md#s16) · [IA local](docs/es/catalog.md#s17) · [Herramientas](docs/es/catalog.md#s18) · [Agentes](docs/es/catalog.md#s19) · [Juegos publicados](docs/es/catalog.md#s20)

Cada entrada explica para qué sirve el proyecto y qué comprobar antes de elegirlo. Los enlaces externos conservan sus propias licencias. La plantilla funciona sin instalar los 200 proyectos. [Método y límites](docs/es/research.md) · [Contribuir](CONTRIBUTING.md) · [Avisos de terceros](THIRD_PARTY.md)
