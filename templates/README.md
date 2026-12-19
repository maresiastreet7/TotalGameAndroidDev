# Android · TotalGameAndroidDev

[Plan](PLAN.md) · [IA / AI](AGENTS.md) · [TotalGameAndroidDev](https://github.com/maresiastreet7/TotalGameAndroidDev)

## Español

Abre esta carpeta en Android Studio con JDK 21, SDK 36 y Build Tools 35.0.0. Lee el plan y revisa sus supuestos. Cambia el identificador de ejemplo antes de distribuir. El archivo `brief.json` contiene las respuestas originales. Revisa y elimina cualquier dato privado antes de compartir el proyecto.

El código original que aporta TotalGameAndroidDev se distribuye bajo la [licencia MIT](LICENSE). Conserva los avisos de autoría y permiso en las copias o partes sustanciales de ese código. El Gradle Wrapper, las dependencias y los recursos externos tienen sus propias condiciones.

En macOS o Linux ejecuta el comando siguiente. En Windows usa `gradlew.bat`. El primer arranque descarga dependencias y la imagen de prueba de Android 16. Para abrir el APK busca `app/build/outputs/apk/debug/app-debug.apk`. Las pruebas de interfaz usan Robolectric. Completa la verificación en un dispositivo real.

## English

Open this folder in Android Studio with JDK 21, SDK 36 and Build Tools 35.0.0. Read the plan and review its assumptions. Replace the sample identifier before distribution. The original answers live in `brief.json`. Check for private details before sharing the project.

The original code supplied by TotalGameAndroidDev is covered by the [MIT license](LICENSE). Keep the copyright and permission notices in copies or substantial portions of that code. The Gradle Wrapper, dependencies and external assets have their own terms.

Run the following command on macOS or Linux. Use `gradlew.bat` on Windows. The first run downloads dependencies and the Android 16 test image. Find the APK in `app/build/outputs/apk/debug/app-debug.apk`. UI tests use Robolectric. Complete verification on a real device.

```sh
./gradlew testDebugUnitTest lintDebug assembleDebug
```

Gradle Wrapper 8.13 · [License / Licencia](gradle/LICENSE) · [Notice / Avisos](gradle/NOTICE)
