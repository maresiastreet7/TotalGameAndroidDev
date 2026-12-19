# Catálogo de Android

[Inicio](../../README.md) · [English](../en/catalog.md) · [Metodología](research.md)

**200 repositorios · 20 categorías · 2026-12-19**

La fecha indica el último envío de código o referencias que registró GitHub al consultar los datos. Comprueba la licencia de la versión y los recursos. ⚠ indica archivo o licencia por revisar. Los proyectos archivados sirven como referencia histórica.

1. [Arquitectura y ejemplos](#s01) · 9
2. [Motores y frameworks](#s02) · 10
3. [Interfaz y accesibilidad](#s03) · 11
4. [Datos locales](#s04) · 8
5. [Red y serialización](#s05) · 11
6. [Gráficos y física](#s06) · 11
7. [Audio, imagen y vídeo](#s07) · 11
8. [Pruebas](#s08) · 12
9. [Gradle y análisis estático](#s09) · 11
10. [Integración continua y distribución](#s10) · 11
11. [Rendimiento y diagnóstico](#s11) · 12
12. [Servicios de juego y pagos](#s12) · 11
13. [Arte, niveles y sonido](#s13) · 12
14. [Kotlin, estado y navegación](#s14) · 11
15. [Privacidad e identidad](#s15) · 7
16. [Hardware y formatos de pantalla](#s16) · 11
17. [IA en el dispositivo](#s17) · 9
18. [Herramientas de desarrollo](#s18) · 10
19. [Agentes y especificaciones](#s19) · 8
20. [Juegos publicados](#s20) · 4

<a name="s01"></a>

## 01 · Arquitectura y ejemplos

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/nowinandroid](https://github.com/android/nowinandroid) | Estudia cómo una aplicación modular de noticias organiza las funciones y comparte datos entre pantallas. | Ejecuta demoDebug con datos locales porque el servidor de producción es privado. | Apache-2.0<br>2026-12-19 |
| [android/architecture-samples](https://github.com/android/architecture-samples) | Sigue el recorrido de una tarea desde la pantalla de Compose hasta el repositorio y Room. | La fuente remota es simulada, así que tendrás que implementar la integración con tu servidor. | Apache-2.0<br>2026-12-19 |
| [android/architecture-templates](https://github.com/android/architecture-templates) | Inicia una aplicación con arquitectura por capas, interfaz en Compose y persistencia con Room. | Elige la rama base para un solo módulo o multimodule para separar responsabilidades entre módulos. | Apache-2.0<br>2026-12-18 |
| [android/compose-samples](https://github.com/android/compose-samples) | Explora cómo Jetchat gestiona el estado de la interfaz y la entrada de texto en una conversación. | Abre cada ejemplo por separado en Android Studio y elige según la interacción que quieras implementar. | Apache-2.0<br>2026-12-11 |
| [android/adaptive-apps-samples](https://github.com/android/adaptive-apps-samples) | Prueba cómo se reorganiza el contenido en varias columnas al cambiar el tamaño de la ventana. | Abre CanonicalLayouts como proyecto independiente y comprueba el diseño en ventanas estrechas y anchas. | Apache-2.0<br>2026-12-17 |
| [android/kotlin-multiplatform-samples](https://github.com/android/kotlin-multiplatform-samples) | Examina cómo Fruitties combina Ktor, Room y ViewModel para descargar, guardar y mostrar datos. | Usa Fruitties para estudiar DataStore porque los responsables retiraron el ejemplo DiceRoller. | Apache-2.0<br>2026-12-19 |
| [skydoves/Pokedex](https://github.com/skydoves/Pokedex) | Estudia cómo un catálogo permite consultar datos sin conexión mediante repositorios, Flow y Room. | La interfaz usa Data Binding, así que adapta la presentación si trabajas con Compose. | Apache-2.0<br>2026-11-28 |
| [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod) | Explora cómo una aplicación publicada integra la gestión de suscripciones y la reproducción de pódcasts. | Para seguir el flujo de reproducción, empieza con un episodio descargado y después prueba la transmisión. | GPL-3.0<br>2026-12-19 |
| [FossifyOrg/Gallery](https://github.com/FossifyOrg/Gallery) | Examina cómo una galería protege la privacidad al eliminar coordenadas GPS de los metadatos EXIF. | Prueba la eliminación de metadatos con copias y verifica qué campos conserva cada formato. | GPL-3.0<br>2026-12-15 |

<a name="s02"></a>

## 02 · Motores y frameworks

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [godotengine/godot](https://github.com/godotengine/godot) | Crea niveles 2D o 3D con escenas reutilizables y expórtalos a Android. | Instala las plantillas de exportación que correspondan a tu versión del editor. | MIT<br>2026-12-18 |
| [godotengine/godot-demo-projects](https://github.com/godotengine/godot-demo-projects) | Estudia cómo las demos de Godot organizan escenas, controles y colisiones antes de adaptar un juego a Android. | Elige la rama de tu versión estable porque master sigue el desarrollo del motor. | MIT<br>2026-12-11 |
| [libgdx/libgdx](https://github.com/libgdx/libgdx) | Comparte la lógica de un juego Java entre Android y escritorio para probar cambios rápidamente. | Aísla los servicios exclusivos de Android en su módulo para mantener la compatibilidad con escritorio. | Apache-2.0<br>2026-12-12 |
| [libgdx/gdx-liftoff](https://github.com/libgdx/gdx-liftoff) | Genera un proyecto Gradle de libGDX con módulos para Android y escritorio. | Comprueba que tienes instalado el JDK 17 o superior para las herramientas actuales de Android. | Apache-2.0<br>2026-12-17 |
| [libsdl-org/SDL](https://github.com/libsdl-org/SDL) | Adapta un juego en C o C++ a Android con audio, eventos táctiles y mandos. | Usa el proyecto Gradle de Android y configura el NDK para compilar el código nativo. | Zlib<br>2026-12-19 |
| [defold/defold](https://github.com/defold/defold) | Combina componentes y scripts en Lua para crear juegos 2D para Android y la web. | Revisa la licencia de Defold antes de comercializar una versión modificada del motor. | ⚠ Revisar<br>2026-12-19 |
| [bevyengine/bevy](https://github.com/bevyengine/bevy) | Organiza un juego en Rust mediante entidades, componentes y sistemas y prueba los ejemplos en Android. | Configura el SDK, el NDK y el destino de compilación de Rust para la arquitectura del dispositivo. | Apache-2.0<br>2026-12-19 |
| [flame-engine/flame](https://github.com/flame-engine/flame) | Integra un juego 2D con sprites y colisiones en una aplicación Flutter para Android. | Consulta la documentación de tu versión porque la rama main puede incluir funciones aún sin publicar. | MIT<br>2026-12-17 |
| [cocos2d/cocos2d-x](https://github.com/cocos2d/cocos2d-x) | Mantén juegos 2D existentes en C++ que usan escenas y acciones de Cocos2d-x. | Verifica la compatibilidad del proyecto con las versiones actuales de Gradle y del NDK antes de actualizarlo. | ⚠ Revisar<br>2025-05-09 |
| [android/games-samples](https://github.com/android/games-samples) | Prueba mandos conectados y estudia cómo ajustar la calidad gráfica según el modo de juego. | Abre el ejemplo de AGDK que corresponda a tu entorno de Android Studio o Visual Studio. | Apache-2.0<br>2026-11-30 |

<a name="s03"></a>

## 03 · Interfaz y accesibilidad

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [androidx/androidx](https://github.com/androidx/androidx) | Adapta una vista de lista y detalle al espacio disponible con Material 3 Adaptive. | Consulta el módulo adaptive-layout y prueba la selección al redimensionar la ventana. | Apache-2.0<br>2026-12-19 |
| [kizitonwose/Calendar](https://github.com/kizitonwose/Calendar) | Crea calendarios semanales o mensuales con celdas personalizadas para mostrar disponibilidad. | Define cómo seleccionar intervalos que incluyan fechas bloqueadas y cómo comunicárselo al usuario. | MIT<br>2026-08-13 |
| [Calvin-LL/Reorderable](https://github.com/Calvin-LL/Reorderable) | Permite reordenar elementos de listas y cuadrículas de Compose mediante arrastre. | Añade acciones para subir y bajar elementos desde el menú de TalkBack. | Apache-2.0<br>2026-04-20 |
| [skydoves/Balloon](https://github.com/skydoves/Balloon) | Muestra ayudas contextuales junto a los controles de Compose durante la primera visita. | La versión 2 usa Compose y requiere adaptar las integraciones anteriores basadas en Views. | Apache-2.0<br>2026-12-19 |
| [patrykandpatrick/vico](https://github.com/patrykandpatrick/vico) | Presenta tendencias de actividad con gráficos de líneas en paneles de Compose. | Acompaña el gráfico con un resumen textual de los cambios más importantes. | Apache-2.0<br>2026-11-28 |
| [airbnb/lottie-android](https://github.com/airbnb/lottie-android) | Reproduce en Android animaciones de After Effects exportadas a JSON con Bodymovin. | Comprueba los efectos del archivo exportado en Android antes de aprobar la animación. | Apache-2.0<br>2026-02-15 |
| [skydoves/Orbital](https://github.com/skydoves/Orbital) | Anima los cambios de tamaño y posición de tarjetas al reorganizar una pantalla de Compose. | Si solo cambia la posición, usa animateMovement para evitar animar también el tamaño. | Apache-2.0<br>2025-10-15 |
| [valentinilk/compose-shimmer](https://github.com/valentinilk/compose-shimmer) | Aplica un brillo animado a los marcadores de contenido mientras se cargan los datos. | Si aparecen incompatibilidades, elige una versión compilada con tu versión de Compose. | Apache-2.0<br>2026-07-09 |
| [chrisbanes/haze](https://github.com/chrisbanes/haze) | Desenfoca el contenido que se desplaza detrás de una barra translúcida en Compose. | En Haze 2, instala solo los módulos necesarios y mantén sus versiones sincronizadas. | Apache-2.0<br>2026-12-18 |
| [SmartToolFactory/Compose-Extended-Gestures](https://github.com/SmartToolFactory/Compose-Extended-Gestures) | Detecta cuándo se pulsa, se arrastra y se suelta un elemento en Compose. | Comprueba si consumir eventos táctiles impide desplazar la lista que contiene el elemento. | Apache-2.0<br>2024-06-18 |
| [google/Accessibility-Test-Framework-for-Android](https://github.com/google/Accessibility-Test-Framework-for-Android) | Automatiza comprobaciones de accesibilidad en vistas de Android y nodos de accesibilidad. | Revisa manualmente si cada descripción explica para qué sirve el control. | Apache-2.0<br>2024-04-03 |

<a name="s04"></a>

## 04 · Datos locales

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/architecture-components-samples](https://github.com/android/architecture-components-samples)<br>⚠ Archivado | Estudia cómo conservar registros al cambiar el esquema de Room con PersistenceMigrationsSample. | Prueba las migraciones desde cada versión de la base de datos que aún admitas. | Apache-2.0<br>2024-12-06 |
| [sqldelight/sqldelight](https://github.com/sqldelight/sqldelight) | Escribe consultas SQL y genera funciones Kotlin con tipos derivados del esquema. | Elige SQLDelight si el equipo prefiere definir las consultas directamente en archivos SQL. | Apache-2.0<br>2026-12-18 |
| [requery/sqlite-android](https://github.com/requery/sqlite-android) | Usa columnas generadas incluso cuando la versión de SQLite del dispositivo carece de esa función. | Para integrarlo con Room, configura RequerySQLiteOpenHelperFactory al crear la base de datos. | Apache-2.0<br>2025-10-14 |
| [sqlcipher/sqlcipher-android](https://github.com/sqlcipher/sqlcipher-android) | Cifra la base de datos local de Room para proteger registros sensibles en disco. | Decide cómo recuperar la clave antes de permitir que los usuarios restauren copias cifradas. | ⚠ Revisar<br>2026-12-15 |
| [objectbox/objectbox-java](https://github.com/objectbox/objectbox-java) | Guarda objetos y busca elementos similares por sus vectores sin salir del dispositivo. | Mide cuánto espacio ocupa el índice vectorial con una colección de tamaño realista. | Apache-2.0<br>2026-11-17 |
| [Tencent/MMKV](https://github.com/Tencent/MMKV) | Guarda ajustes de uso frecuente en archivos mapeados en memoria mediante MMKV. | Si necesitas compatibilidad con dispositivos de 32 bits, revisa la rama 1.3.x de soporte prolongado. | ⚠ Revisar<br>2026-12-18 |
| [russhwolf/multiplatform-settings](https://github.com/russhwolf/multiplatform-settings) | Comparte la lógica de preferencias entre Android e iOS desde un módulo común de Kotlin. | En Android, elige entre SharedPreferences para acceso síncrono y DataStore para operaciones asíncronas. | Apache-2.0<br>2025-09-07 |
| [android/platform-samples](https://github.com/android/platform-samples) | Consulta las imágenes locales con MediaStore y gestiona el acceso parcial a la galería. | Actualiza la lista al volver a la aplicación porque los permisos pueden haber cambiado. | Apache-2.0<br>2026-12-11 |

<a name="s05"></a>

## 05 · Red y serialización

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [lysine-dev/okhttp](https://github.com/lysine-dev/okhttp) | Envía solicitudes HTTP y reutiliza conexiones entre llamadas al mismo servidor. | Cierra el cuerpo de cada respuesta para liberar los recursos de la conexión. | Apache-2.0<br>2026-12-19 |
| [lysine-dev/retrofit](https://github.com/lysine-dev/retrofit) | Define llamadas REST mediante interfaces anotadas y recibe respuestas tipadas en Kotlin o Java. | Añade un conversor compatible con el formato de respuesta de tu API. | Apache-2.0<br>2026-12-19 |
| [google/volley](https://github.com/google/volley) | Encola solicitudes HTTP pequeñas y cancélalas por etiqueta cuando se cierre la pantalla. | Volley mantiene las respuestas en memoria, así que evita usarlo para descargas grandes. | Apache-2.0<br>2026-08-27 |
| [ktorio/ktor](https://github.com/ktorio/ktor) | Comparte un cliente HTTP basado en corrutinas entre Android y otras plataformas Kotlin. | Elige un motor compatible con cada plataforma y comprueba si admite las funciones que necesitas. | Apache-2.0<br>2026-12-18 |
| [apollographql/apollo-kotlin](https://github.com/apollographql/apollo-kotlin) | Genera modelos Kotlin para los campos que seleccionas en cada consulta GraphQL. | Actualiza el esquema local antes de compilar consultas que usen campos nuevos. | MIT<br>2026-12-08 |
| [square/moshi](https://github.com/square/moshi) | Convierte respuestas JSON en objetos Kotlin y personaliza el tratamiento de tipos mediante adaptadores. | Para clases Kotlin, configura la generación de adaptadores o añade el adaptador de reflexión. | Apache-2.0<br>2026-12-14 |
| [Kotlin/kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization) | Serializa modelos Kotlin compartidos en JSON sin recurrir a la reflexión. | Usa la misma versión de Kotlin y del complemento de compilación para serialización. | Apache-2.0<br>2026-12-18 |
| [protocolbuffers/protobuf](https://github.com/protocolbuffers/protobuf) | Define mensajes binarios mediante esquemas compartidos entre Android y servicios escritos en otros lenguajes. | Reserva los números de los campos eliminados para evitar que se reutilicen accidentalmente. | ⚠ Revisar<br>2026-12-19 |
| [square/wire](https://github.com/square/wire) | Genera modelos Kotlin o Java a partir de esquemas de Protocol Buffers. | Limita la generación a los tipos que usa la aplicación si compartes esquemas grandes. | Apache-2.0<br>2026-12-18 |
| [grpc/grpc-java](https://github.com/grpc/grpc-java) | Invoca servicios gRPC desde Android mediante clientes Java generados a partir de archivos proto. | En Android, elige el transporte OkHttp y la variante ligera de Protobuf. | Apache-2.0<br>2026-12-18 |
| [grpc/grpc-kotlin](https://github.com/grpc/grpc-kotlin) | Consume llamadas gRPC con funciones de suspensión y recibe secuencias de mensajes mediante Flow. | Configura también la generación de mensajes Java que utiliza el cliente Kotlin. | Apache-2.0<br>2025-12-19 |

<a name="s06"></a>

## 06 · Gráficos y física

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [KhronosGroup/Vulkan-Samples](https://github.com/KhronosGroup/Vulkan-Samples) | Compara cómo cambia la latencia al variar el número de imágenes de la cadena de presentación en Android. | Consulta los límites de la superficie antes de elegir cuántas imágenes solicitar. | Apache-2.0<br>2026-12-14 |
| [SaschaWillems/Vulkan](https://github.com/SaschaWillems/Vulkan) | Estudia cómo dibujar cientos de objetos repetidos mediante instancias en Vulkan con C++. | Comprueba las extensiones que exige cada ejemplo antes de probarlo en móviles de gama baja. | MIT<br>2026-11-26 |
| [GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator) | Agrupa búferes y texturas en bloques de memoria para reducir las asignaciones directas en Vulkan. | La interfaz admite C, pero debes compilar la implementación en C++ con el NDK. | MIT<br>2026-10-26 |
| [zeux/volk](https://github.com/zeux/volk) | Carga funciones de Vulkan en tiempo de ejecución para detectar su disponibilidad al iniciar el juego. | Prepara una ruta de renderizado alternativa si falla la inicialización del cargador en Android. | MIT<br>2026-12-18 |
| [KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software) | Convierte texturas a KTX2 con Basis Universal para distribuir los mismos recursos en distintas GPU móviles. | Elige un formato de destino compatible con la GPU y mide el tiempo de transcodificación. | ⚠ Revisar<br>2026-12-18 |
| [google/agi](https://github.com/google/agi) | Inspecciona las llamadas de dibujo y los recursos de un fotograma Vulkan capturado en Android. | Verifica la compatibilidad del dispositivo y del controlador antes de planificar mediciones con contadores de GPU. | Apache-2.0<br>2026-04-13 |
| [g-truc/glm](https://github.com/g-truc/glm) | Calcula matrices de cámara y proyección en C++ con operaciones similares a las de GLSL. | Para Vulkan, activa GLM_FORCE_DEPTH_ZERO_TO_ONE antes de incluir GLM si usas la proyección predeterminada. | ⚠ Revisar<br>2026-04-07 |
| [recp/cglm](https://github.com/recp/cglm) | Calcula rotaciones con cuaterniones y transforma vectores en código nativo escrito en C. | Respeta la alineación de matrices y vectores al usar las funciones SIMD. | MIT<br>2026-10-26 |
| [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) | Simula vehículos y cuerpos rígidos en escenarios 3D con detección de colisiones en paralelo. | Configura C++17 en el NDK y mide el coste de los hilos en móviles modestos. | MIT<br>2026-12-16 |
| [erincatto/box2d](https://github.com/erincatto/box2d) | Simula saltos, plataformas móviles y contactos entre cuerpos en juegos de desplazamiento lateral. | Define una conversión entre metros y píxeles para mantener escalas físicas adecuadas. | MIT<br>2026-12-19 |
| [bulletphysics/bullet3](https://github.com/bulletphysics/bullet3) | Combina cuerpos rígidos y deformables para simular objetos que chocan con una tela en 3D. | Ajusta la densidad de la malla de tela según el rendimiento del móvil objetivo. | ⚠ Revisar<br>2026-10-09 |

<a name="s07"></a>

## 07 · Audio, imagen y vídeo

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [google/oboe](https://github.com/google/oboe) | Genera sonido de baja latencia al tocar las teclas de un piano virtual. | La biblioteca está escrita en C++ y requiere integrar el NDK de Android. | Apache-2.0<br>2026-12-18 |
| [JorenSix/TarsosDSP](https://github.com/JorenSix/TarsosDSP) | Detecta la frecuencia fundamental de una cuerda de guitarra con el algoritmo YIN para crear un afinador. | Revisa las obligaciones de la licencia GPLv3 antes de distribuir la aplicación. | GPL-3.0<br>2026-06-18 |
| [massoudss/waveformSeekBar](https://github.com/massoudss/waveformSeekBar) | Permite avanzar por una nota de voz arrastrando el dedo sobre su forma de onda. | Proporciona las amplitudes directamente o añade la biblioteca Amplitude para extraerlas de archivos. | ⚠ Revisar<br>2024-01-16 |
| [coil-kt/coil](https://github.com/coil-kt/coil) | Carga portadas de álbumes desde direcciones web con AsyncImage en Jetpack Compose. | En Coil 3, añade un módulo de red como coil-network-okhttp para descargar imágenes. | Apache-2.0<br>2026-12-19 |
| [bumptech/glide](https://github.com/bumptech/glide) | Muestra miniaturas de vídeos y GIF animados en una galería con desplazamiento rápido. | Si ya utilizas OkHttp, añade su integración para que Glide reutilice tu cliente. | ⚠ Revisar<br>2026-12-19 |
| [meta/fresco](https://github.com/meta/fresco) | Muestra imágenes locales y remotas junto con animaciones WebP en una conversación. | Comprueba que tu aplicación admita como mínimo el nivel 23 de la API de Android. | MIT<br>2026-12-18 |
| [panpf/sketch](https://github.com/panpf/sketch) | Carga fotos respetando su orientación EXIF y pausa las descargas al desplazarte por la galería. | Elige el módulo de interfaz según uses Compose Multiplatform o vistas de Android. | Apache-2.0<br>2026-10-29 |
| [davemorrissey/subsampling-scale-image-view](https://github.com/davemorrissey/subsampling-scale-image-view) | Permite ampliar planos de gran tamaño cargando solo las regiones visibles de la imagen. | En proyectos con AndroidX, utiliza el artefacto específico cuyo nombre termina en -androidx. | Apache-2.0<br>2024-04-22 |
| [androidx/media](https://github.com/androidx/media) | Reproduce episodios de audio y vídeo con ExoPlayer y ofrece controles desde la pantalla de bloqueo. | Añade media3-session para los controles externos y usa la misma versión en todos los módulos. | Apache-2.0<br>2026-12-19 |
| [PierfrancescoSoffritti/android-youtube-player](https://github.com/PierfrancescoSoffritti/android-youtube-player) | Integra vídeos de YouTube en las lecciones de una aplicación educativa para Android. | El reproductor utiliza la API IFrame de YouTube dentro de un WebView y requiere conexión. | MIT<br>2026-11-13 |
| [CarGuo/GSYVideoPlayer](https://github.com/CarGuo/GSYVideoPlayer) | Reproduce vídeos consecutivos en una lista y ajusta la pantalla al girar el dispositivo. | El motor elegido determina la implementación de caché y Media3 utiliza SimpleCache. | Apache-2.0<br>2026-12-16 |

<a name="s08"></a>

## 08 · Pruebas

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/testing-samples](https://github.com/android/testing-samples) | Aprende a comprobar listas y fragmentos con ejemplos ejecutables de Espresso. | Elige el ejemplo que corresponda al componente que quieras probar. | Apache-2.0<br>2025-07-18 |
| [android/android-test](https://github.com/android/android-test) | Ejecuta pruebas instrumentadas con AndroidJUnitRunner y comprueba interacciones de usuario con Espresso. | Reserva un emulador o dispositivo para ejecutar las pruebas instrumentadas. | Apache-2.0<br>2026-12-18 |
| [robolectric/robolectric](https://github.com/robolectric/robolectric) | Prueba componentes de Android en una JVM local sin iniciar un emulador. | Comprueba en dispositivos reales los comportamientos que dependan del hardware. | ⚠ Revisar<br>2026-12-19 |
| [mockk/mockk](https://github.com/mockk/mockk) | Simula dependencias de Kotlin y verifica las llamadas a funciones suspendidas. | Usa mockk-android para pruebas instrumentadas y mockk-jvm para pruebas locales. | Apache-2.0<br>2026-12-18 |
| [cashapp/turbine](https://github.com/cashapp/turbine) | Comprueba el orden de los valores que emite un Flow de Kotlin y detecta errores. | Si el flujo nunca termina, cancela la recopilación tras comprobar los valores esperados. | Apache-2.0<br>2026-12-15 |
| [cashapp/paparazzi](https://github.com/cashapp/paparazzi) | Genera capturas de vistas y componentes de Compose sin iniciar un emulador. | Fija el tema y la configuración del dispositivo para obtener comparaciones reproducibles. | Apache-2.0<br>2026-12-19 |
| [takahirom/roborazzi](https://github.com/takahirom/roborazzi) | Captura estados de la interfaz durante pruebas de integración con Robolectric y compara las imágenes. | Activa los gráficos nativos de Robolectric para capturar pantallas de Android en la JVM. | Apache-2.0<br>2026-12-19 |
| [pedrovgs/Shot](https://github.com/pedrovgs/Shot) | Compara capturas de pruebas instrumentadas con imágenes de referencia mediante tareas de Gradle. | Usa la misma densidad de pantalla al generar y verificar las referencias. | Apache-2.0<br>2026-01-16 |
| [KasperskyLab/Kaspresso](https://github.com/KasperskyLab/Kaspresso) | Combina Espresso y UI Automator para probar pantallas de la aplicación y diálogos del sistema. | Limita los reintentos para que las demoras de la interfaz sigan siendo visibles. | Apache-2.0<br>2026-10-13 |
| [mobile-dev-inc/Maestro](https://github.com/mobile-dev-inc/Maestro) | Describe en YAML un recorrido de inicio de sesión y ejecútalo en Android. | Prefiere identificadores estables si el texto de los botones cambia según el idioma. | Apache-2.0<br>2026-12-18 |
| [appium/appium-uiautomator2-driver](https://github.com/appium/appium-uiautomator2-driver) | Automatiza aplicaciones nativas e híbridas de Android desde clientes de Appium con UI Automator. | Comprueba qué versión del controlador admite tu servidor de Appium antes de actualizar. | Apache-2.0<br>2026-12-18 |
| [google/android-emulator-container-scripts](https://github.com/google/android-emulator-container-scripts) | Prepara contenedores Docker con emuladores de Android para ejecutar pruebas en integración continua. | Comprueba que el servidor Linux permita acceder a KVM desde el contenedor. | Apache-2.0<br>2026-10-06 |

<a name="s09"></a>

## 09 · Gradle y análisis estático

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [detekt/detekt](https://github.com/detekt/detekt) | Detecta funciones demasiado complejas y otros problemas de mantenimiento en código Kotlin. | Usa una línea base para detectar problemas nuevos mientras corriges los existentes. | Apache-2.0<br>2026-12-19 |
| [ktlint/ktlint](https://github.com/ktlint/ktlint) | Comprueba el estilo de los archivos Kotlin y corrige automáticamente errores de formato. | Comparte las preferencias en .editorconfig para que el equipo use las mismas reglas. | MIT<br>2026-12-19 |
| [JLLeitschuh/ktlint-gradle](https://github.com/JLLeitschuh/ktlint-gradle) | Ejecuta las comprobaciones y el formateo de ktlint desde tareas de Gradle. | Excluye los archivos generados para evitar que el formateador modifique código que se regenerará. | MIT<br>2026-12-15 |
| [diffplug/spotless](https://github.com/diffplug/spotless) | Aplica formatos coherentes a archivos Java, Kotlin y scripts de Gradle. | Limita el formateo a archivos modificados desde una referencia de Git para facilitar la revisión. | Apache-2.0<br>2026-12-18 |
| [mrmans0n/compose-rules](https://github.com/mrmans0n/compose-rules) | Comprueba convenciones de nombres y el uso de modificadores en funciones de Jetpack Compose. | Elige la integración con detekt o ktlint para evitar avisos duplicados. | Apache-2.0<br>2026-12-17 |
| [slackhq/compose-lints](https://github.com/slackhq/compose-lints) | Detecta problemas de diseño en las API de Compose mediante Android Lint. | Revisa qué reglas coinciden con las convenciones del equipo antes de tratar los avisos como errores. | Apache-2.0<br>2026-12-18 |
| [ben-manes/gradle-versions-plugin](https://github.com/ben-manes/gradle-versions-plugin) | Consulta qué dependencias y complementos de Gradle tienen versiones más recientes. | Configura filtros de versiones si quieres excluir las versiones preliminares del informe. | Apache-2.0<br>2026-11-21 |
| [autonomousapps/dependency-analysis-gradle-plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) | Identifica dependencias sin usar y sugiere cuándo cambiar de api a implementation. | Comprueba los usos por reflexión antes de eliminar una dependencia que parece innecesaria. | Apache-2.0<br>2026-12-18 |
| [dropbox/dependency-guard](https://github.com/dropbox/dependency-guard) | Compara las dependencias resueltas de cada variante con una lista de referencia. | Revisa las dependencias transitivas nuevas antes de actualizar la lista de referencia. | Apache-2.0<br>2026-06-26 |
| [slackhq/keeper](https://github.com/slackhq/keeper) | Genera reglas de conservación para R8 a partir de las referencias de androidTest. | Úsalo cuando las pruebas instrumentadas necesiten acceder a código que R8 podría eliminar. | Apache-2.0<br>2026-06-02 |
| [runningcode/gradle-doctor](https://github.com/runningcode/gradle-doctor) | Detecta problemas de configuración de Gradle como la falta de JAVA_HOME. | Decide qué problemas del entorno deben detener la compilación y cuáles solo requieren un aviso. | Apache-2.0<br>2026-12-15 |

<a name="s10"></a>

## 10 · Integración continua y distribución

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [actions/setup-java](https://github.com/actions/setup-java) | Instala el JDK que necesita Gradle para compilar la aplicación Android en GitHub Actions. | Elige una versión compatible con Gradle y con el complemento de Android. | MIT<br>2026-12-19 |
| [android-actions/setup-android](https://github.com/android-actions/setup-android) | Prepara el SDK de Android y añade adb y sdkmanager a la ruta de ejecución. | Comprueba si el equipo autoriza la aceptación automática de las licencias del SDK. | MIT<br>2026-12-05 |
| [gradle/actions](https://github.com/gradle/actions) | Reutiliza la caché de Gradle entre compilaciones de Android en GitHub Actions. | Desactiva la caché de Gradle en setup-java si ya la gestiona setup-gradle. | ⚠ Revisar<br>2026-12-19 |
| [ReactiveCircus/android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner) | Ejecuta pruebas instrumentadas en emuladores con distintas versiones de Android mediante una matriz de GitHub Actions. | En Linux, comprueba el acceso a KVM para acelerar el emulador. | Apache-2.0<br>2026-12-16 |
| [google/bundletool](https://github.com/google/bundletool) | Genera APK a partir de un Android App Bundle para probar la instalación localmente. | Usa la configuración del dispositivo para reproducir qué APK recibiría desde Google Play. | Apache-2.0<br>2025-12-15 |
| [r0adkll/sign-android-release](https://github.com/r0adkll/sign-android-release) | Firma archivos APK o AAB desde GitHub Actions antes de distribuirlos. | Guarda la clave y las contraseñas como secretos porque Base64 no cifra los datos. | MIT<br>2026-05-20 |
| [actions/upload-artifact](https://github.com/actions/upload-artifact) | Conserva APK e informes de pruebas para descargarlos desde la ejecución de GitHub Actions. | Incluye la variante en cada nombre para evitar conflictos entre compilaciones paralelas. | MIT<br>2026-10-07 |
| [wzieba/Firebase-Distribution-Github-Action](https://github.com/wzieba/Firebase-Distribution-Github-Action) | Distribuye compilaciones de Android a grupos de prueba mediante Firebase App Distribution. | Usa credenciales de una cuenta de servicio porque Firebase ha desaconsejado el token de acceso heredado. | MIT<br>2025-03-28 |
| [r0adkll/upload-google-play](https://github.com/r0adkll/upload-google-play) | Sube un AAB firmado al canal de pruebas internas de Google Play desde GitHub Actions. | Comprueba que la cuenta de servicio tenga permiso para publicar en el canal elegido. | MIT<br>2026-12-16 |
| [Triple-T/gradle-play-publisher](https://github.com/Triple-T/gradle-play-publisher) | Publica fichas de Google Play y promueve versiones entre canales mediante tareas de Gradle. | El proyecto está en mantenimiento y acepta contribuciones, pero ignora los informes de errores. | MIT<br>2026-11-12 |
| [fastlane/fastlane](https://github.com/fastlane/fastlane) | Automatiza la captura de pantallas y la publicación de versiones de Android en Google Play. | Fija las versiones de las dependencias de Ruby con Bundler para reproducir el entorno de publicación. | MIT<br>2026-12-19 |

<a name="s11"></a>

## 11 · Rendimiento y diagnóstico

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/performance-samples](https://github.com/android/performance-samples) | Mide el arranque y la fluidez del desplazamiento en listas con los ejemplos de Macrobenchmark. | Adapta los recorridos a tu aplicación y compara versiones en el mismo dispositivo físico. | Apache-2.0<br>2026-12-19 |
| [google/perfetto](https://github.com/google/perfetto) | Consulta trazas del sistema con SQL para identificar qué hilos ocupan la CPU durante el arranque. | Activa los eventos del planificador antes de grabar para distinguir esperas de tiempo de ejecución. | Apache-2.0<br>2026-12-19 |
| [square/leakcanary](https://github.com/square/leakcanary) | Identifica qué referencias mantienen en memoria una actividad después de destruirla. | Reserva el análisis para compilaciones de depuración porque los volcados de memoria pueden pausar la aplicación. | Apache-2.0<br>2026-12-18 |
| [square/curtains](https://github.com/square/curtains) | Registra eventos táctiles en actividades y diálogos para investigar interacciones que parecen perderse. | Evita tareas costosas en los interceptores para que la medición no retrase los eventos táctiles. | Apache-2.0<br>2026-12-08 |
| [square/papa](https://github.com/square/papa) | Recoge eventos de arranque con PapaEventListener para medir el rendimiento en producción. | Square advierte que la API puede cambiar en cualquier momento. | Apache-2.0<br>2026-12-18 |
| [ChuckerTeam/chucker](https://github.com/ChuckerTeam/chucker) | Inspecciona solicitudes y respuestas de OkHttp directamente en el dispositivo durante la depuración. | Usa la variante inactiva en producción y oculta las cabeceras de autorización durante las pruebas. | Apache-2.0<br>2026-12-18 |
| [JakeWharton/timber](https://github.com/JakeWharton/timber) | Envía mensajes a Logcat durante el desarrollo y dirige errores a otro destino en producción. | Instala un Tree al iniciar la aplicación para que los mensajes lleguen a su destino. | Apache-2.0<br>2026-12-19 |
| [open-telemetry/opentelemetry-android](https://github.com/open-telemetry/opentelemetry-android) | Instrumenta automáticamente la aplicación para observar el rendimiento durante sesiones de usuarios reales. | Configura un exportador y el destino de la telemetría antes de verificar la recepción de datos. | Apache-2.0<br>2026-12-19 |
| [DataDog/dd-sdk-android](https://github.com/DataDog/dd-sdk-android) | Reenvía registros de Timber a Datadog para investigar errores en Android y Android TV. | Filtra los mensajes de depuración antes de enviarlos para controlar el volumen de datos. | Apache-2.0<br>2026-12-19 |
| [getsentry/sentry-java](https://github.com/getsentry/sentry-java) | Relaciona excepciones de Android con trazas de rendimiento en Sentry para investigar operaciones lentas. | Sube los archivos de correspondencias de R8 de cada versión para interpretar las trazas ofuscadas. | MIT<br>2026-12-18 |
| [bugsnag/bugsnag-android](https://github.com/bugsnag/bugsnag-android) | Reconstruye los pasos previos a un cierre inesperado mediante los eventos registrados por BugSnag. | Revisa qué datos personales contienen los eventos antes de adjuntarlos a los informes. | ⚠ Revisar<br>2026-12-17 |
| [ACRA/acra](https://github.com/ACRA/acra) | Personaliza los informes de fallos de Android y envíalos a un servidor propio por HTTP. | Si alojas el receptor, debes gestionar el almacenamiento y la consulta de los informes. | Apache-2.0<br>2026-12-18 |

<a name="s12"></a>

## 12 · Servicios de juego y pagos

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [playgameservices/android-basic-samples](https://github.com/playgameservices/android-basic-samples)<br>⚠ Archivado | Explora cómo guardar partidas con Snapshots y publicar puntuaciones desde un juego Android. | Para probar TypeANumber, crea los logros y las clasificaciones y configura sus identificadores. | Apache-2.0<br>2021-10-05 |
| [playgameservices/play-games-plugin-for-unity](https://github.com/playgameservices/play-games-plugin-for-unity) | Desbloquea logros y muestra las clasificaciones de Google Play Games desde Unity. | Si usas ProGuard, incorpora las reglas del complemento antes de probar la versión de producción. | ⚠ Revisar<br>2026-12-04 |
| [heroiclabs/nakama-java](https://github.com/heroiclabs/nakama-java) | Conecta un juego Android en Java con Nakama para buscar rivales y gestionar partidas en tiempo real. | Necesitas un servidor Nakama y el permiso INTERNET en el manifiesto de Android. | Apache-2.0<br>2024-12-02 |
| [heroiclabs/nakama-unity](https://github.com/heroiclabs/nakama-unity) | Incorpora grupos de jugadores, chat y emparejamiento a un juego multijugador en Unity. | Si el servidor debe validar movimientos, implementa allí las reglas de la partida. | ⚠ Revisar<br>2026-11-08 |
| [PlayFab/UnitySDK](https://github.com/PlayFab/UnitySDK) | Usa PlayFab desde Unity para iniciar sesiones y almacenar el progreso de cada jugador. | Configura el identificador del título y mantén las claves secretas fuera del juego distribuido. | Apache-2.0<br>2026-12-11 |
| [firebase/firebase-android-sdk](https://github.com/firebase/firebase-android-sdk) | Sincroniza perfiles de jugadores con Firestore y ajusta la dificultad mediante Remote Config. | El repositorio excluye el código fuente de Firebase Authentication y Google Analytics. | Apache-2.0<br>2026-12-18 |
| [firebase/quickstart-android](https://github.com/firebase/quickstart-android) | Prueba los ejemplos de Firebase en Android Studio antes de integrar notificaciones o bases de datos. | Registra cada aplicación de ejemplo con su identificador y descarga el archivo de configuración correspondiente. | Apache-2.0<br>2026-12-10 |
| [RevenueCat/purchases-android](https://github.com/RevenueCat/purchases-android) | Gestiona suscripciones de Google Play y comprueba qué jugadores tienen acceso a contenido prémium. | El SDK requiere Android 6 y las pantallas de compra integradas requieren Android 7 o posterior. | MIT<br>2026-12-18 |
| [godot-sdk-integrations/godot-google-play-billing](https://github.com/godot-sdk-integrations/godot-google-play-billing) | Vende monedas virtuales y desbloquea niveles mediante compras de Google Play en Godot. | Usa la rama principal con Godot 4.2 o posterior y consulta la rama 1.x para versiones anteriores. | MIT<br>2026-09-25 |
| [google/play-asset-delivery-unity](https://github.com/google/play-asset-delivery-unity) | Distribuye mapas y texturas de Unity mediante paquetes de recursos descargables de Google Play. | Si ofreces mapas bajo demanda, comprueba que la descarga haya terminado antes de cargarlos. | ⚠ Revisar<br>2025-04-03 |
| [google/play-in-app-updates-unity](https://github.com/google/play-in-app-updates-unity) | Avisa a los jugadores desde Unity cuando Google Play tenga una actualización disponible. | Elige actualizaciones flexibles para cambios opcionales e inmediatas cuando la versión anterior impida jugar en línea. | ⚠ Revisar<br>2025-02-05 |

<a name="s13"></a>

## 13 · Arte, niveles y sonido

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [mapeditor/tiled](https://github.com/mapeditor/tiled) | Diseña mapas de teselas y marca colisiones, portales y puntos de aparición en capas de objetos. | Antes de elegir TMX o JSON, comprueba qué formatos y capas admite tu importador. | ⚠ Revisar<br>2026-12-17 |
| [deepnight/ldtk](https://github.com/deepnight/ldtk) | Define entidades con campos personalizados y genera terreno automáticamente mediante reglas de colocación de teselas. | Si cargas niveles por separado, incluye los archivos externos de cada nivel en el paquete de Android. | MIT<br>2026-11-24 |
| [aseprite/aseprite](https://github.com/aseprite/aseprite) | Anima personajes por fotogramas y exporta hojas de sprites con etiquetas para cada movimiento. | Consulta la licencia de Aseprite antes de redistribuir una compilación del editor. | ⚠ Revisar<br>2026-12-17 |
| [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Dibuja teselas y previsualiza su repetición para detectar uniones visibles en los fondos. | Para conservar los bordes del pixel art, prueba el filtrado por vecino más cercano en Android. | MIT<br>2026-12-18 |
| [blender/blender](https://github.com/blender/blender) | Modela personajes de baja densidad poligonal, crea esqueletos y anima ciclos de marcha. | Comprueba en el dispositivo cómo afectan los huesos y los materiales al tiempo de renderizado. | ⚠ Revisar<br>2026-12-19 |
| [KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO) | Exporta escenas animadas de Blender como archivos GLB para cargarlas en el juego. | Convierte los materiales procedimentales en texturas cuando glTF no pueda representar sus nodos. | Apache-2.0<br>2026-12-16 |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | Automatiza la eliminación de recursos duplicados y el redimensionado de texturas en modelos glTF. | Comprueba qué extensiones admite el cargador de Android antes de activar la compresión. | MIT<br>2026-12-18 |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | Genera versiones simplificadas de las mallas para mostrar objetos lejanos con menos triángulos. | Revisa las siluetas y las costuras de textura antes de fijar el grado de simplificación. | MIT<br>2026-12-13 |
| [BinomialLLC/basis_universal](https://github.com/BinomialLLC/basis_universal) | Comprime texturas una vez y transcodifícalas al formato que admita la GPU de cada dispositivo. | Compara ETC1S y UASTC según el tamaño de descarga, la calidad visual y el tiempo de carga. | Apache-2.0<br>2026-12-07 |
| [audacity/audacity](https://github.com/audacity/audacity) | Recorta grabaciones, elimina ruido de fondo y ajusta el volumen de los diálogos. | Escucha las voces en altavoces de móvil para comprobar si se entienden con la música. | ⚠ Revisar<br>2026-12-18 |
| [LMMS/lmms](https://github.com/LMMS/lmms) | Compón música por patrones y exporta bucles separados para exploración y combate. | Prueba el bucle con el códec final para detectar pausas entre repeticiones. | GPL-2.0<br>2026-12-18 |
| [chr15m/jsfxr](https://github.com/chr15m/jsfxr) | Genera efectos retro de saltos, disparos y monedas ajustando el tono y la envolvente. | Exporta los efectos como WAV si prefieres evitar una dependencia de JavaScript en Android. | Unlicense<br>2026-05-05 |

<a name="s14"></a>

## 14 · Kotlin, estado y navegación

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [google/dagger](https://github.com/google/dagger) | Inyecta dependencias en actividades y modelos de vista con Hilt. | Elige el componente que debe conservar cada instancia durante las rotaciones de pantalla. | Apache-2.0<br>2026-12-19 |
| [InsertKoinIO/koin](https://github.com/InsertKoinIO/koin) | Define módulos de Kotlin para proporcionar servicios compartidos y crear modelos de vista. | Activa el complemento del compilador para detectar dependencias ausentes durante la compilación. | Apache-2.0<br>2026-12-18 |
| [evant/kotlin-inject](https://github.com/evant/kotlin-inject) | Genera implementaciones de componentes que construyen objetos a partir de sus dependencias. | Configura KSP y define qué instancias deben durar tanto como el componente. | Apache-2.0<br>2026-01-07 |
| [Kotlin/kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) | Ejecuta tareas en paralelo y combina sus resultados con corrutinas de Kotlin. | Vincula cada tarea al ciclo de vida adecuado para cancelar el trabajo innecesario. | Apache-2.0<br>2026-12-18 |
| [ReactiveCircus/FlowBinding](https://github.com/ReactiveCircus/FlowBinding) | Convierte clics y cambios de texto en flujos de Kotlin para filtrar eventos. | Úsalo con vistas tradicionales de Android y cancela la suscripción al destruir la vista. | Apache-2.0<br>2023-03-09 |
| [cashapp/molecule](https://github.com/cashapp/molecule) | Combina datos en funciones de Compose que producen un StateFlow para la pantalla. | Elige la recomposición inmediata si el contexto carece de reloj de fotogramas. | Apache-2.0<br>2026-12-15 |
| [orbit-mvi/orbit-mvi](https://github.com/orbit-mvi/orbit-mvi) | Procesa acciones en un ViewModel y emite efectos puntuales como avisos al usuario. | Decide qué información debe seguir visible al recrear la pantalla y guárdala en el estado. | Apache-2.0<br>2026-08-31 |
| [arkivanov/MVIKotlin](https://github.com/arkivanov/MVIKotlin) | Centraliza el estado de una función en un Store y reproduce sus cambios al depurar. | Define el alcance de cada Store y elige por separado cómo gestionar la navegación. | Apache-2.0<br>2026-11-01 |
| [arkivanov/Decompose](https://github.com/arkivanov/Decompose) | Organiza pantallas en componentes con ciclos de vida propios y navegación anidada. | Define qué componente padre controla la pila de navegación de cada sección. | Apache-2.0<br>2026-12-19 |
| [adrielcafe/voyager](https://github.com/adrielcafe/voyager) | Gestiona una pila de pantallas de Compose dentro de una sola actividad. | Decide si cada ScreenModel pertenece a una pantalla o se comparte mediante el navegador. | MIT<br>2026-06-06 |
| [slackhq/circuit](https://github.com/slackhq/circuit) | Separa la lógica de presentación de cada pantalla de Compose del código que dibuja la interfaz. | Define qué estado expone el presentador y qué eventos puede enviarle la interfaz. | Apache-2.0<br>2026-12-19 |

<a name="s15"></a>

## 15 · Privacidad e identidad

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/identity-samples](https://github.com/android/identity-samples) | Compara cómo Credential Manager ofrece claves de acceso, contraseñas e inicio de sesión con Google. | Configura tu servidor para verificar las claves de acceso en tu propio dominio. | Apache-2.0<br>2026-11-03 |
| [openid/AppAuth-Android](https://github.com/openid/AppAuth-Android) | Inicia sesiones con OpenID Connect en una pestaña del navegador sin pedir contraseñas dentro de la aplicación. | Registra la misma URI de redirección en el proveedor de identidad y en la aplicación. | Apache-2.0<br>2026-03-22 |
| [google/accompanist](https://github.com/google/accompanist) | Actualiza la interfaz de Jetpack Compose según el permiso de cámara que haya concedido el usuario. | Solicita el permiso al pulsar un botón para evitar solicitudes repetidas durante la recomposición. | Apache-2.0<br>2025-08-18 |
| [permissions-dispatcher/PermissionsDispatcher](https://github.com/permissions-dispatcher/PermissionsDispatcher) | Usa anotaciones para separar la explicación de un permiso de la respuesta ante una denegación. | En Kotlin, elige entre las extensiones KTX y el procesamiento de anotaciones con kapt. | Apache-2.0<br>2023-11-10 |
| [auth0/Auth0.Android](https://github.com/auth0/Auth0.Android) | Guarda las credenciales de Auth0 y renueva automáticamente los tokens de acceso caducados. | Para renovar la sesión sin intervención del usuario, solicita acceso sin conexión y conserva el token de renovación. | MIT<br>2026-12-18 |
| [bitwarden/android](https://github.com/bitwarden/android) | Estudia cómo un gestor de contraseñas integra el autocompletado y el desbloqueo biométrico en Android. | Usa la aplicación como referencia y adapta el flujo a tus propias reglas de desbloqueo. | GPL-3.0<br>2026-12-19 |
| [duckduckgo/Android](https://github.com/duckduckgo/Android) | Examina cómo el navegador permite borrar el historial y los datos de navegación desde la interfaz principal. | Inicializa los submódulos de Git antes de compilar el navegador para explorar estos controles. | Apache-2.0<br>2026-12-19 |

<a name="s16"></a>

## 16 · Hardware y formatos de pantalla

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/camera-samples](https://github.com/android/camera-samples) | Compara cómo implementar la vista previa y la captura de fotos con CameraX y Camera2. | Comprueba las capacidades de cada cámara antes de ofrecer controles manuales. | ⚠ Revisar<br>2026-11-03 |
| [phyphox/phyphox-android](https://github.com/phyphox/phyphox-android) | Estudia cómo registrar y representar la aceleración del teléfono en experimentos de física. | Revisa las obligaciones de la GPL antes de redistribuir una versión modificada. | GPL-3.0<br>2026-12-14 |
| [googlemaps/android-maps-compose](https://github.com/googlemaps/android-maps-compose) | Integra mapas interactivos en Compose y sincroniza la posición de la cámara con la interfaz. | Configura una clave del SDK de Maps para Android y habilita la facturación del proyecto. | Apache-2.0<br>2026-12-19 |
| [googlemaps/android-maps-utils](https://github.com/googlemaps/android-maps-utils) | Agrupa marcadores cercanos y genera mapas de calor a partir de coordenadas geográficas. | Usa agrupaciones para contar ubicaciones y mapas de calor para comparar densidades. | Apache-2.0<br>2026-12-18 |
| [nordicsemi/Android-BLE-Library](https://github.com/nordicsemi/Android-BLE-Library) | Organiza las lecturas y escrituras GATT en una cola para comunicarte con periféricos Bluetooth LE. | Para descubrir dispositivos cercanos necesitas la API de Android o una biblioteca de escaneo. | BSD-3-Clause<br>2026-12-18 |
| [nordicsemi/Android-Scanner-Compat-Library](https://github.com/nordicsemi/Android-Scanner-Compat-Library) | Filtra anuncios Bluetooth LE y recibe resultados por lotes en distintas versiones de Android. | Mide el consumo de batería cuando la biblioteca emule por software el filtrado de anuncios. | BSD-3-Clause<br>2026-12-12 |
| [google-ar/arcore-android-sdk](https://github.com/google-ar/arcore-android-sdk) | Detecta superficies y coloca objetos virtuales que mantengan su posición al mover el teléfono. | Comprueba la compatibilidad con ARCore antes de activar la experiencia de realidad aumentada. | ⚠ Revisar<br>2026-12-08 |
| [android/wear-os-samples](https://github.com/android/wear-os-samples) | Intercambia datos entre un reloj Wear OS y un teléfono mediante Data Layer. | Prueba la sincronización con dispositivos vinculados y comprueba qué sucede al perder la conexión. | Apache-2.0<br>2026-12-19 |
| [android/health-samples](https://github.com/android/health-samples) | Recoge métricas de actividad del reloj y estudia cómo compartir registros mediante Health Connect. | Elige Health Services para medir en el reloj y Health Connect para intercambiar registros entre aplicaciones. | Apache-2.0<br>2026-12-18 |
| [android/tv-samples](https://github.com/android/tv-samples) | Construye un catálogo de vídeos navegable con mando siguiendo el ejemplo de JetStreamCompose. | Verifica que el foco siga visible al desplazarte entre filas con la cruceta. | Apache-2.0<br>2026-11-18 |
| [android/car-samples](https://github.com/android/car-samples) | Explora cómo mostrar puntos de recarga mediante las plantillas de Car App Library. | Distingue entre la proyección desde el teléfono con Android Auto y la ejecución local en Android Automotive OS. | Apache-2.0<br>2026-06-03 |

<a name="s17"></a>

## 17 · IA en el dispositivo

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [google-ai-edge/gallery](https://github.com/google-ai-edge/gallery) | Compara modelos generativos en tu teléfono Android con las mismas preguntas e imágenes. | Descarga los modelos antes de trabajar sin conexión y comprueba cuánto espacio ocupan. | Apache-2.0<br>2026-12-18 |
| [google-ai-edge/LiteRT](https://github.com/google-ai-edge/LiteRT) | Integra un modelo de segmentación para separar el fondo de la imagen en tiempo real. | Mide la latencia en cada dispositivo antes de elegir entre CPU y GPU. | Apache-2.0<br>2026-12-19 |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | Extrae puntos de referencia de la mano para controlar una interfaz Android mediante movimientos de los dedos. | Convierte las coordenadas del modelo al sistema de la pantalla antes de dibujar los puntos. | Apache-2.0<br>2026-12-18 |
| [google-ai-edge/mediapipe-samples](https://github.com/google-ai-edge/mediapipe-samples) | Prueba el reconocimiento de gestos con CameraX y visualiza los resultados sobre el vídeo. | Ajusta los umbrales de confianza con grabaciones representativas para reducir las detecciones falsas. | Apache-2.0<br>2026-12-19 |
| [pytorch/executorch](https://github.com/pytorch/executorch) | Ejecuta modelos de PyTorch exportados en Android mediante las bibliotecas de integración del proyecto. | Comprueba que el motor elegido admite las operaciones del modelo antes de distribuir la aplicación. | ⚠ Revisar<br>2026-12-19 |
| [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm) | Compila modelos de lenguaje para generar respuestas locales en una aplicación Android con MLCEngine. | Verifica la compatibilidad con Vulkan y mide el consumo de memoria con conversaciones largas. | Apache-2.0<br>2026-12-12 |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Transcribe grabaciones en Android sin enviar el audio a un servidor. | Empieza con los modelos tiny o base y conserva la estructura de carpetas del ejemplo. | MIT<br>2026-12-11 |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Genera subtítulos en directo a partir del micrófono de un dispositivo Android sin conexión. | Elige un modelo que admita reconocimiento continuo y cubra los idiomas previstos. | Apache-2.0<br>2026-12-19 |
| [alphacep/vosk-android-demo](https://github.com/alphacep/vosk-android-demo) | Prueba el reconocimiento de voz y la identificación de hablantes sin conexión en Android. | Usa un modelo acústico del idioma de destino y prueba voces con distintos acentos. | Apache-2.0<br>2025-12-08 |

<a name="s18"></a>

## 18 · Herramientas de desarrollo

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy) | Duplica la pantalla del móvil en el ordenador y controla la aplicación con teclado y ratón. | La retransmisión de audio requiere Android 11 o una versión posterior. | Apache-2.0<br>2026-12-18 |
| [Genymobile/gnirehtet](https://github.com/Genymobile/gnirehtet) | Comparte la conexión a internet del ordenador con un móvil Android mediante ADB. | El proyecto solo atiende problemas graves y admite tráfico IPv4. | Apache-2.0<br>2024-08-11 |
| [yume-chan/ya-webadb](https://github.com/yume-chan/ya-webadb) | Incorpora comandos ADB en una herramienta web con un cliente escrito en TypeScript. | Para conectar dispositivos por USB, el navegador debe admitir WebUSB. | MIT<br>2026-12-17 |
| [pbreault/adb-idea](https://github.com/pbreault/adb-idea) | Reinicia la aplicación o borra sus datos desde el menú de Android Studio. | Elige reiniciar sin borrar datos si quieres conservar la sesión del usuario. | Apache-2.0<br>2026-05-11 |
| [AndroidIDEOfficial/AndroidIDE](https://github.com/AndroidIDEOfficial/AndroidIDE)<br>⚠ Archivado | Edita y compila aplicaciones Android directamente en el móvil con un editor visual de atributos. | El proyecto ya no recibe mantenimiento, así que comprueba la compatibilidad con tu SDK. | GPL-3.0<br>2024-10-18 |
| [Sketchware-Pro/Sketchware-Pro](https://github.com/Sketchware-Pro/Sketchware-Pro) | Diseña pantallas y programa la lógica de una aplicación Android con bloques visuales desde el móvil. | Resulta útil para prototipos cuando prefieres conectar bloques en una pantalla táctil. | ⚠ Revisar<br>2026-12-19 |
| [airbnb/Showkase](https://github.com/airbnb/Showkase) | Genera un catálogo navegable de componentes, colores y estilos tipográficos de Jetpack Compose. | Proporciona datos de ejemplo con PreviewParameter para los componentes que requieren argumentos. | Apache-2.0<br>2026-10-26 |
| [google/android-classyshark](https://github.com/google/android-classyshark)<br>⚠ Archivado | Explora las clases y dependencias de un APK sin abrir el proyecto original. | Úsalo para examinar el contenido compilado cuando solo tienes el paquete distribuido. | Apache-2.0<br>2023-05-19 |
| [crowdin/android-studio-plugin](https://github.com/crowdin/android-studio-plugin) | Sube cadenas nuevas a Crowdin y descarga traducciones desde Android Studio. | Necesitas acceso al proyecto de Crowdin para sincronizar los archivos de recursos. | MIT<br>2026-11-27 |
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | Coordina la traducción de archivos strings.xml de Android con el equipo desde el navegador. | Elige entre administrar tu propia instancia o usar el servicio alojado de Weblate. | GPL-3.0<br>2026-12-19 |

<a name="s19"></a>

## 19 · Agentes y especificaciones

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [android/skills](https://github.com/android/skills) | Instala r8-analyzer para que el agente investigue problemas de optimización con R8 en Android. | Especifica la habilidad al instalarla porque el comando predeterminado solo instala android-cli. | Apache-2.0<br>2026-12-17 |
| [agentsmd/agents.md](https://github.com/agentsmd/agents.md) | Documenta en AGENTS.md los comandos de Gradle y las convenciones de Kotlin del proyecto. | Comprueba que tu asistente lea las instrucciones específicas de cada módulo. | MIT<br>2026-09-10 |
| [github/spec-kit](https://github.com/github/spec-kit) | Convierte los requisitos de una pantalla de Compose en una especificación, un plan y tareas. | Revisa los criterios de aceptación antes de que el agente genere las tareas. | MIT<br>2026-12-17 |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | Describe cómo cambiará la navegación de una aplicación existente mediante una propuesta y diferencias de especificación. | Antes de archivar el cambio, verifica que las pruebas cubran el comportamiento nuevo. | MIT<br>2026-12-19 |
| [obra/superpowers](https://github.com/obra/superpowers) | Guía al agente desde el diseño de un ViewModel hasta su implementación mediante pruebas. | Reserva el proceso completo para cambios que justifiquen una revisión previa del diseño. | MIT<br>2026-12-18 |
| [openai/codex](https://github.com/openai/codex) | Pide a Codex que reproduzca un fallo de Gradle y pruebe una corrección desde la terminal. | Comprueba que el entorno del agente tenga acceso al JDK y al SDK de Android. | Apache-2.0<br>2026-12-19 |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | Refactoriza clases Kotlin relacionadas desde la terminal y revisa los cambios en Git. | Limita los archivos de la conversación para controlar el consumo de contexto del modelo. | Apache-2.0<br>2026-05-22 |
| [mobile-next/mobile-mcp](https://github.com/mobile-next/mobile-mcp) | Permite que un agente recorra el inicio de sesión en un emulador Android mediante MCP. | Usa una cuenta de prueba porque el agente puede interactuar con la aplicación abierta. | Apache-2.0<br>2026-12-17 |

<a name="s20"></a>

## 20 · Juegos publicados

| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |
| --- | --- | --- | --- |
| [Anuken/Mindustry](https://github.com/Anuken/Mindustry) | Estudia cómo un juego de estrategia separa la simulación del lanzador de Android. | Revisa las dependencias de Arc y los pasos de compilación de la rama elegida. | GPL-3.0<br>2026-11-18 |
| [00-Evan/shattered-pixel-dungeon](https://github.com/00-Evan/shattered-pixel-dungeon) | Explora cómo compartir las reglas de un juego por turnos entre móvil y escritorio. | Lee las condiciones de distribución del proyecto antes de publicar una variante. | GPL-3.0<br>2026-12-17 |
| [yairm210/Unciv](https://github.com/yairm210/Unciv) | Examina cómo organizar reglas de estrategia configurables y traducir una interfaz de juego compleja. | Prueba el coste de procesar un turno con mapas grandes en móviles modestos. | MPL-2.0<br>2026-12-13 |
| [supertuxkart/stk-code](https://github.com/supertuxkart/stk-code) | Investiga cómo adaptar un juego de carreras 3D a dispositivos con OpenGL ES. | Descarga los recursos por separado y revisa sus licencias antes de reutilizarlos. | ⚠ Revisar<br>2026-12-11 |
