# Crea y modifica tu primer juego para Android

[English](../en/tutorials.md) · [Guía de instalación](guide.md) · [Inicio](../../README.md)

Ejecuta los comandos desde la raíz del repositorio. En Windows, sustituye `python3` por `py -3`. Usa una carpeta nueva para cada proyecto. Para volver a compilar después de editar, usa `check`.

## 1. Prueba un juego o una app

Con Python 3.10 o superior puedes abrir el diseñador local en el navegador. Sigue la dirección local que aparece en la terminal y mantenla abierta mientras trabajas.

```sh
python3 tg.py designer
```

Selecciona **Echo Tiles** y pulsa **Jugar** en la demo. Observa qué número se ilumina y repítelo cuando aparezca «Tu turno». Selecciona **Sin IA** y **Código ZIP**. Pulsa **Crear proyecto** y descarga `source.zip` desde el panel de resultados. Al extraerlo puedes abrirlo en Android Studio. En **Mis proyectos** encontrarás el historial local.

Para cambiar el juego con IA, elige un proveedor instalado. Describe un juego en una frase. Añade una regla que puedas comprobar, como «Un toque incorrecto termina la ronda». Cuando acabes, detén el servidor con Ctrl+C.

Para compilar en Android, sigue la [guía de instalación](guide.md) y ejecuta `python3 tg.py doctor`. Comprueba que detecta JDK 21, Android SDK Platform 36 y Build Tools 35.0.0. La primera compilación necesita internet para descargar dependencias.

Elige un ejemplo y ejecuta su comando. Cada uno ejecuta las pruebas y Lint y genera un APK de depuración y un AAB de lanzamiento sin firmar.

```sh
python3 tg.py run --brief examples/memory.json --out out/echo --bundle
python3 tg.py run --brief examples/game.json --out out/lumen --bundle
python3 tg.py run --brief examples/app.json --out out/tally --bundle
```

### Prueba en un móvil o emulador

En Android Studio, elige **File → Open** y selecciona la carpeta generada que contiene `settings.gradle.kts`, por ejemplo `out/echo`. Selecciona JDK 21 para Gradle y espera a que termine la sincronización. Inicia un emulador con API 24 o superior en **Device Manager**, o activa la depuración USB en un móvil con Android 7 o superior, conéctalo y autoriza el ordenador. Selecciona el dispositivo y la configuración **app** y pulsa **Run ▶**.

| Proyecto | Qué probar |
| --- | --- |
| Echo Tiles | Observa las cuatro casillas numeradas de la cuadrícula de 2×2. Repite los destellos en orden. Comprueba que la siguiente secuencia crece, falla a propósito y vuelve a jugar. |
| Lumen Relay | Toca el rombo iluminado y luego una casilla vacía. Solo el primer toque debe sumar. Pausa, espera y continúa para comprobar el reloj. |
| Pocket Tally | Suma uno sin conexión, vuelve a abrir la app y comprueba el total guardado. Deshaz varias veces y verifica que el contador nunca baja de cero. |

Para probar el APK directamente, conecta un único dispositivo autorizado, ejecuta `adb devices` y luego `adb install -r out/echo/app/build/outputs/apk/debug/app-debug.apk`. Abre Echo Tiles desde el menú de aplicaciones. El archivo `app/build/outputs/bundle/release/app-release.aab` requiere firma antes de distribuirlo.

## 2. Reduce las rondas de Lumen Relay a diez segundos

Genera Lumen Relay con el comando anterior. Abre `out/lumen` en Android Studio y usa **Navigate → File** para localizar cada archivo dentro de `app/src`.

1. En `Round.kt` añade `const val ROUND_MS = 10_000L` después de los imports, fuera de la clase. Usa `var left: Long = ROUND_MS,` en el constructor y `left = ROUND_MS` al reiniciar en `toggle`.
2. En `MainActivity.kt` usa `state?.getLong("left") ?: ROUND_MS,` para dar prioridad al tiempo guardado.
3. En `main/res/values/strings.xml` cambia el mensaje `ready` para que diga «10 seconds». En `main/res/values-es/strings.xml` usa «10 segundos».
4. En `RoundTest.kt`, cambia los dos tiempos restantes esperados de `pauseFreezesTimeAndInput` a `9_000L` y `8_000L`. Conserva los instantes de la pausa simulada. En `deadlineExcludesHitAndReplayKeepsRecord` usa `9_999` y `10_000` para los dos toques, `11_000` para reiniciar y `10_000L` para la comprobación final del tiempo. Solo cuenta el toque justo anterior al límite.

```sh
python3 tg.py check out/lumen --bundle
```

Ejecuta la app de nuevo. Termina una ronda con un punto. Al repetir, debes tener diez segundos y cero puntos y conservar el récord.

## 3. Crea un juego original con un agente

Copia [game.json](../../examples/game.json) a `orbit.json` en la raíz del repositorio. Usa `es` en `lang`, `Orbit Courier` en `name` y `dev.example.orbitcourier` en `package`. Escribe en `goal` «Toca para cambiar entre dos órbitas y recoger paquetes». En `acceptance` indica «Cada paquete suma una sola vez. Una colisión termina la partida. Reiniciar pone la puntuación a cero».

Desde la terminal, elige una herramienta de línea de comandos que tengas instalada y con sesión iniciada. El proveedor puede recibir archivos del proyecto y cobrar por el uso. Para Claude Code, ejecuta

```sh
python3 tg.py run --brief orbit.json --out out/orbit --claude --bundle
```

Para Codex CLI, sustituye `--claude` por `--codex`. Revisa los cambios y `DELIVERY.md`. Abre `out/orbit` en Android Studio y prueba las tres reglas. Tras las correcciones, ejecuta `python3 tg.py check out/orbit --bundle`.
