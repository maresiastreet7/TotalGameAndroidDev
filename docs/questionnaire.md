# Descubrimiento para Android / Android discovery

[Inicio](../README.md) · [Home](../README.en.md) · [Preguntas completas / Full prompts](../catalog/questions.json)

**ES** · Esta tabla resume las decisiones principales. Para responder al formulario completo usa `python3 tg.py studio` o `python3 tg.py ask --lang es --type game`. Cambia `game` por `app` para aplicaciones. Aparecen 16 preguntas sobre juegos o 14 sobre apps. El objetivo es obligatorio. Las respuestas opcionales vacías se marcan como supuestos en `PLAN.md`.

**EN** · This table summarizes the main decisions. Use `python3 tg.py studio` or `python3 tg.py ask --lang en --type game` for the full form. Replace `game` with `app` for applications. You will see 16 questions for games or 14 for apps. The goal is required. Blank optional answers become marked assumptions in `PLAN.md`.


**ES** Extrae las respuestas del encargo y del repositorio. Pregunta en el idioma del usuario solo por decisiones pendientes que cambien el resultado. Agrúpalas en un mensaje. Anota supuestos reversibles y continúa con el trabajo independiente.

**EN** Use the request and repository to answer first. Ask in the user's language only about unresolved choices that change the outcome. Bundle them in one message. Record reversible assumptions and proceed with independent work.

| Decisión | Pregunta en español | Question in English | Si falta respuesta / Default |
|---|---|---|---|
| Objetivo / Goal | ¿Quién lo usará, en qué situación y qué resultado indicará éxito? | Who will use it, when, and what outcome shows success? | Demostrar una tarea completa / Demonstrate one complete task |
| Alcance / Scope | ¿Qué debe funcionar en la primera versión y qué puede esperar? | What must work in the first version and what can wait? | Un recorrido esencial y recuperación de errores / One core flow with error recovery |
| App | ¿Qué introduce la persona, qué obtiene y qué debe conservar al volver? | What does the user enter, receive and need on return? | Guardado local de datos necesarios / Save required data locally |
| Juego / Game | ¿Qué acción se repite, cómo se controla, qué cambia y cuándo termina la partida? | What action repeats, how is it controlled, what changes and when does a run end? | Una ronda táctil con respuesta inmediata, pausa y reinicio / One touch-controlled round with immediate feedback, pause and restart |
| Dispositivos / Devices | ¿Qué versiones, pantallas, idiomas y necesidades de acceso importan? | Which versions, screens, languages and access needs matter? | Respetar el proyecto, probar móvil y pantalla grande / Keep project settings, test phone and large screen |
| Datos / Data | ¿Qué debe funcionar sin red y qué datos deben salir del dispositivo, para qué y durante cuánto tiempo? | What must work offline and what data must leave the device, why and for how long? | Sin cuenta, rastreo ni permisos innecesarios / No account, tracking or unnecessary permissions |
| Entrega / Delivery | ¿Quién revisa la entrega, en qué formato y con qué prueba? | Who reviews the deliverable, in what form and with what test? | Código, APK de depuración si compila e instrucciones de prueba / Source, debug APK if build succeeds and test steps |

## Puntos de decisión / Decision gates

- **Antes de construir / Before building.** Si falta la finalidad y hay opciones incompatibles, aclarar el resultado principal. / If the purpose is unclear and options conflict, clarify the core outcome.
- **Antes de integrar / Before integrating.** Confirmar requisitos pendientes de datos sensibles, público infantil, pagos, derechos de recursos y servicios de pago. Usar datos ficticios y recursos propios mientras tanto. / Resolve open questions about sensitive data, child audiences, payments, asset rights and paid services. Use synthetic data and original assets meanwhile.
- **Antes de distribuir / Before distributing.** Verificar autorización, destino, firma y declaraciones de privacidad aplicables. / Verify authorization, destination, signing and applicable privacy disclosures.

## Pruebas de aceptación / Acceptance checks

- **App.** Con datos válidos, completar la tarea y comprobar el resultado al reabrir. Con entrada inválida, corregir sin perder otros campos. / Complete the task with valid data and check the expected state after reopening. Correct invalid input without losing other fields.
- **Juego / Game.** Iniciar, controlar, pausar, reanudar, terminar y repetir. Comprobar que la pausa detiene el reloj y que el reinicio restablece la ronda. / Start, control, pause, resume, finish and replay. Verify pause freezes the timer and restart resets round state.
- **Android.** Compilar, instalar y ejecutar el recorrido sin bloqueos. Probar sin red, con permiso denegado si procede, al volver del fondo y con TalkBack y texto ampliado en menús. Registrar dispositivo, versión, resultados y pruebas pendientes. / Build, install and complete the flow without crashes or hangs. Test offline, with denied permissions where relevant, after backgrounding and with TalkBack and enlarged text in menus. Record device, OS, outcomes and unrun checks.

## Fuentes / Sources

Enlaces comprobados con curl, HTTP 200 / Links checked with curl, HTTP 200.

- [GitHub Spec Kit feature template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) — Historias priorizadas y criterios medibles / Prioritized stories and measurable outcomes.
- [arc42 §1](https://docs.arc42.org/section-1/) — Objetivos y partes interesadas / Goals and stakeholders.
- [arc42 §10](https://docs.arc42.org/section-10/) — Escenarios de calidad verificables / Testable quality scenarios.
- [Nuclino GDD](https://www.nuclino.com/articles/game-design-document-template) — Plantilla de diseño y mecánicas / Game design and mechanics template.
- [Android core quality](https://developer.android.com/docs/quality-guidelines/core-app-quality) — Compatibilidad, estabilidad y experiencia / Compatibility, stability and UX.
- [Android privacy checklist](https://developer.android.com/privacy-and-security/about) — Minimización de datos y permisos / Data and permission minimization.
- [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing) — Pruebas manuales con tecnologías de asistencia / Manual assistive technology tests.
- [Android vitals for games](https://developer.android.com/games/optimize/vitals) — Seguimiento de fallos y rendimiento / Crash and performance monitoring.
