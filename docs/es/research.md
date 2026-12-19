# Estudio de herramientas Android

[Inicio](../../README.md) · [English](../en/research.md) · [Catálogo](catalog.md) · [Guía](guide.md)

## Lo que conviene decidir primero

Para un juego de toques, memoria o puzles con pocas animaciones, empieza con la plantilla Kotlin. Puedes probar las reglas en la JVM, cambiar las vistas y generar APK y AAB con un solo sistema de compilación. Si necesitas editar mapas visualmente, simular física continua o exportar a varias plataformas, el motor cambia la estructura del proyecto. Elígelo antes de construir escenas o comprar recursos.

| Necesidad | Ruta recomendada y fuentes | Prueba decisiva antes de ampliar |
| --- | --- | --- |
| Juego de reflejos, cartas o tablero | [Plantilla nativa](../../templates/android) con vistas, estado Kotlin y reloj monotónico | Simula toques en el límite de tiempo, rotación y segundo plano. Mide latencia en el dispositivo objetivo. |
| Plataformas 2D o escenas 3D con editor | [Godot](https://github.com/godotengine/godot) y [demos](https://github.com/godotengine/godot-demo-projects) de la misma versión | Exporta una escena pequeña a Android y verifica controles, relación de aspecto y coste de texturas. |
| Juego en JVM para móvil y escritorio | [libGDX](https://github.com/libgdx/libgdx) y [Liftoff](https://github.com/libgdx/gdx-liftoff) | Comparte las reglas en el módulo común. Comprueba en Android la pérdida de contexto gráfico y el audio al reanudar. |
| Proyecto nativo existente en C++ | [SDL](https://github.com/libsdl-org/SDL), [Oboe](https://github.com/google/oboe) y [ejemplos de Android](https://github.com/android/games-samples) | Genera un binario ARM64. Valida la compatibilidad con [páginas de 16 KB](https://developer.android.com/guide/practices/page-sizes), el tamaño final y la tasa de fotogramas. |
| App con navegación y datos persistentes | [Now in Android](https://github.com/android/nowinandroid), [Compose](https://github.com/android/compose-samples) y [SQLDelight](https://github.com/sqldelight/sqldelight) | Empieza con una pantalla. Prueba migración, datos vacíos, proceso recreado y fallo de red antes de modularizar. |
| Multijugador y cuentas | [Nakama](https://github.com/heroiclabs/nakama-java) o [Firebase](https://github.com/firebase/firebase-android-sdk) según el modelo de servidor | Simula desconexión y repetición de mensajes. Define quién valida la partida, el presupuesto, la región y el borrado de cuenta. |
| IA local | [LiteRT](https://github.com/google-ai-edge/LiteRT) o [ExecuTorch](https://github.com/pytorch/executorch) según el modelo | Prueba un modelo pequeño en el móvil más limitado. Anota RAM, latencia, batería y licencia de los pesos. |

Solo las rutas nativas de juego y app se generan con `tg.py`. Para otro motor crea su proyecto con las herramientas oficiales, lleva allí el cuestionario y adapta las instrucciones y las pruebas al sistema de compilación elegido.

## De la idea a la entrega

1. **Definir una prueba.** Convierte «quiero un juego rápido» en «si toco el objetivo sumo un punto, tocar fuera no cambia el marcador y al segundo 20 se cierra la ronda». Escribe los casos límite antes de generar la interfaz.
2. **Separar reglas de presentación.** Para el juego, prueba el reloj con instantes simulados. Para la app, comprueba los límites del contador y la restauración. Añade persistencia compleja solo cuando se necesiten relaciones, búsquedas o migraciones.
3. **Probar el dispositivo más débil.** Si el objetivo es 60 FPS, cada fotograma tiene unos 16,7 ms. Captura una traza con [Perfetto](https://github.com/google/perfetto) y revisa los fotogramas lentos durante una sesión prolongada. El promedio puede ocultar tirones. Comprueba consumo, audio, entradas, rotación y reanudación.
4. **Presupuestar recursos.** Una textura RGBA de 2048 × 2048 ocupa 16 MiB sin compresión ni niveles mip. Cuatro ya suman 64 MiB. Calcula memoria tras decodificar. Compara atlas, formatos de GPU y carga por escenas en dispositivos reales.
5. **Verificar distribución.** Prueba instalación limpia y actualización conservando datos. Revisa permisos, políticas de público infantil, ficha de datos, licencias y firma. Comprueba la [política de API objetivo](https://developer.android.com/google/play/requirements/target-sdk) vigente antes de subir nada.

## Cómo se seleccionaron los repositorios

La revisión del **19 de diciembre de 2026** abarca 200 repositorios públicos únicos en 20 áreas. Se consultaron las descripciones y archivos README de los proyectos, ejemplos de Android y documentación de los proveedores. Se contrastaron los identificadores, las redirecciones, la visibilidad, el archivo, la licencia detectada y la fecha de envío mediante la [API de GitHub](https://docs.github.com/en/rest/repos/repos#get-a-repository). Cada enlace del [catálogo](catalog.md) lleva a la fuente primaria. Los criterios de inclusión fueron utilidad concreta en un flujo Android, documentación que permita empezar y una decisión técnica que convenga explicar.

| Dato de la muestra | Cómo interpretarlo |
| --- | --- |
| 196 sin archivar y 4 archivados | Los archivos son referencias históricas. Para proyectos nuevos evita depender de ellos. |
| 23 con último envío anterior al 19 de diciembre de 2025 | Revisa incidencias, últimas versiones y compatibilidad real. Un envío puede corresponder solo a documentación. |
| 120 Apache-2.0 y 39 MIT | Verifica licencia y avisos de la etiqueta exacta. Los nombres son los que detectó GitHub. |
| 15 con otras licencias identificadas y 26 por revisar | Revisa los términos de cada componente. Cuando la licencia no esté clara, limita el uso a consulta hasta aclarar derechos. |

Los grupos de actividad y licencia se solapan. La fecha es `pushed_at`, no una garantía de mantenimiento. El estudio no incluye auditorías legales ni de seguridad de cada repositorio. La validación de compilación cubre los tres proyectos generados. No se descargan ni ejecutan las otras herramientas al usar el generador.

## Preguntas y automatización

El [cuestionario](../questionnaire.md) combina historias y criterios de aceptación de GitHub Spec Kit, escenarios de calidad de arc42, preguntas de diseño de juegos y guías de Android sobre privacidad, accesibilidad y rendimiento. Sus [18 preguntas](../../catalog/questions.json) incluyen 12 comunes, 4 exclusivas de juegos y 2 de apps. La IA debe resolver primero lo que pueda deducir del encargo, marcar supuestos reversibles y aislar las decisiones que requieran autorización.

La [matriz de integración continua](../../.github/workflows/verify.yml) genera los tres ejemplos desde cero, ejecuta las pruebas de Kotlin y de interfaz, analiza con Lint y guarda artefactos temporales. En la primera instalación la imagen de Robolectric se descarga mediante Gradle. Esta vía permite reutilizar su caché y configuración de red. Las pruebas de carga, GPU, tacto físico y compatibilidad entre fabricantes requieren dispositivos.
