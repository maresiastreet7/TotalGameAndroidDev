# Android catalog

[Home](../../README.en.md) · [Español](../es/catalog.md) · [Method](research.md)

**200 repositories · 20 categories · 2026-12-19**

Dates show GitHub’s last recorded push at the time of review. Check the license for your selected version and its assets. ⚠ marks an archive or a license to review. Archived projects are historical references.

1. [Architecture and samples](#s01) · 9
2. [Engines and frameworks](#s02) · 10
3. [UI and accessibility](#s03) · 11
4. [Local storage](#s04) · 8
5. [Networking and serialization](#s05) · 11
6. [Graphics and physics](#s06) · 11
7. [Audio, images and video](#s07) · 11
8. [Testing](#s08) · 12
9. [Gradle and static analysis](#s09) · 11
10. [CI and distribution](#s10) · 11
11. [Performance and diagnostics](#s11) · 12
12. [Game services and billing](#s12) · 11
13. [Art, levels and sound](#s13) · 12
14. [Kotlin, state and navigation](#s14) · 11
15. [Privacy and identity](#s15) · 7
16. [Hardware and form factors](#s16) · 11
17. [On-device AI](#s17) · 9
18. [Development tools](#s18) · 10
19. [Agents and specifications](#s19) · 8
20. [Published games](#s20) · 4

<a name="s01"></a>

## 01 · Architecture and samples

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/nowinandroid](https://github.com/android/nowinandroid) | Study how a modular news app organizes features and shares data across screens. | Run demoDebug with local data because the production server is private. | Apache-2.0<br>2026-12-19 |
| [android/architecture-samples](https://github.com/android/architecture-samples) | Trace a task from the Compose screen through the repository to Room. | The remote source is simulated, so you’ll need to implement integration with your server. | Apache-2.0<br>2026-12-19 |
| [android/architecture-templates](https://github.com/android/architecture-templates) | Start an app with layered architecture, a Compose interface and Room persistence. | Choose the base branch for one module or multimodule to split responsibilities across modules. | Apache-2.0<br>2026-12-18 |
| [android/compose-samples](https://github.com/android/compose-samples) | Explore how Jetchat handles UI state and text input in a conversation. | Open each sample separately in Android Studio and choose based on the interaction you want to implement. | Apache-2.0<br>2026-12-11 |
| [android/adaptive-apps-samples](https://github.com/android/adaptive-apps-samples) | Test how content reflows across columns as the window changes size. | Open CanonicalLayouts as a standalone project and check the layout in narrow and wide windows. | Apache-2.0<br>2026-12-17 |
| [android/kotlin-multiplatform-samples](https://github.com/android/kotlin-multiplatform-samples) | Examine how Fruitties combines Ktor, Room and ViewModel to fetch, store and display data. | Use Fruitties to study DataStore because the maintainers removed the DiceRoller sample. | Apache-2.0<br>2026-12-19 |
| [skydoves/Pokedex](https://github.com/skydoves/Pokedex) | Study how a catalog supports offline browsing through repositories, Flow and Room. | The interface uses Data Binding, so adapt the presentation layer if you use Compose. | Apache-2.0<br>2026-11-28 |
| [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod) | Explore how a released app integrates subscription management and podcast playback. | To trace the playback flow, start with a downloaded episode and then try streaming. | GPL-3.0<br>2026-12-19 |
| [FossifyOrg/Gallery](https://github.com/FossifyOrg/Gallery) | Examine how a gallery protects privacy by removing GPS coordinates from EXIF metadata. | Test metadata removal on copies and verify which fields each format retains. | GPL-3.0<br>2026-12-15 |

<a name="s02"></a>

## 02 · Engines and frameworks

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [godotengine/godot](https://github.com/godotengine/godot) | Build 2D or 3D levels with reusable scenes and export them to Android. | Install the export templates that match your editor version. | MIT<br>2026-12-18 |
| [godotengine/godot-demo-projects](https://github.com/godotengine/godot-demo-projects) | Study how Godot demos organize scenes, controls and collisions before adapting a game for Android. | Choose the branch for your stable release because master tracks engine development. | MIT<br>2026-12-11 |
| [libgdx/libgdx](https://github.com/libgdx/libgdx) | Share Java game logic between Android and desktop builds to test changes quickly. | Keep Android services in their platform module to preserve desktop compatibility. | Apache-2.0<br>2026-12-12 |
| [libgdx/gdx-liftoff](https://github.com/libgdx/gdx-liftoff) | Generate a libGDX Gradle project with Android and desktop modules. | Check that you have JDK 17 or later installed for current Android tools. | Apache-2.0<br>2026-12-17 |
| [libsdl-org/SDL](https://github.com/libsdl-org/SDL) | Port a C or C++ game to Android with audio, touch events and controller support. | Use the Android Gradle project and configure the NDK to compile native code. | Zlib<br>2026-12-19 |
| [defold/defold](https://github.com/defold/defold) | Combine components and Lua scripts to build 2D games for Android and the web. | Review the Defold license before selling a modified version of the engine. | ⚠ Review<br>2026-12-19 |
| [bevyengine/bevy](https://github.com/bevyengine/bevy) | Structure a Rust game around entities, components and systems and test the examples on Android. | Configure the SDK, NDK and Rust compilation target for your device architecture. | Apache-2.0<br>2026-12-19 |
| [flame-engine/flame](https://github.com/flame-engine/flame) | Embed a 2D game with sprites and collisions in a Flutter app for Android. | Use the documentation for your release because the main branch may include unreleased features. | MIT<br>2026-12-17 |
| [cocos2d/cocos2d-x](https://github.com/cocos2d/cocos2d-x) | Maintain existing 2D games written in C++ that use Cocos2d-x scenes and actions. | Check project compatibility with current Gradle and NDK versions before upgrading. | ⚠ Review<br>2025-05-09 |
| [android/games-samples](https://github.com/android/games-samples) | Test paired controllers and learn how to adjust graphics quality to match the selected game mode. | Open the AGDK sample that matches your Android Studio or Visual Studio setup. | Apache-2.0<br>2026-11-30 |

<a name="s03"></a>

## 03 · UI and accessibility

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [androidx/androidx](https://github.com/androidx/androidx) | Adapt a list and detail layout to available space with Material 3 Adaptive. | Explore the adaptive-layout module and test item selection while resizing the window. | Apache-2.0<br>2026-12-19 |
| [kizitonwose/Calendar](https://github.com/kizitonwose/Calendar) | Build weekly or monthly calendars with custom day cells that show availability. | Decide how to handle ranges containing blocked dates and explain that behavior to users. | MIT<br>2026-08-13 |
| [Calvin-LL/Reorderable](https://github.com/Calvin-LL/Reorderable) | Let users drag items to reorder Compose lists and grids. | Add actions to move items up and down from the TalkBack menu. | Apache-2.0<br>2026-04-20 |
| [skydoves/Balloon](https://github.com/skydoves/Balloon) | Show contextual tips beside Compose controls during a user’s first visit. | Version 2 uses Compose and requires changes to older integrations built with Views. | Apache-2.0<br>2026-12-19 |
| [patrykandpatrick/vico](https://github.com/patrykandpatrick/vico) | Show activity trends with line charts in Compose dashboards. | Include a text summary of the most important changes alongside the chart. | Apache-2.0<br>2026-11-28 |
| [airbnb/lottie-android](https://github.com/airbnb/lottie-android) | Play After Effects animations exported to JSON with Bodymovin in Android apps. | Check the exported effects on Android before signing off on the animation. | Apache-2.0<br>2026-02-15 |
| [skydoves/Orbital](https://github.com/skydoves/Orbital) | Animate card size and position changes when rearranging a Compose screen. | When only the position changes, use animateMovement to avoid animating size as well. | Apache-2.0<br>2025-10-15 |
| [valentinilk/compose-shimmer](https://github.com/valentinilk/compose-shimmer) | Apply a shimmer effect to content placeholders while data loads. | If compatibility issues arise, choose a release built with your version of Compose. | Apache-2.0<br>2026-07-09 |
| [chrisbanes/haze](https://github.com/chrisbanes/haze) | Blur content scrolling behind a translucent app bar in Compose. | With Haze 2, install only the modules you need and keep their versions aligned. | Apache-2.0<br>2026-12-18 |
| [SmartToolFactory/Compose-Extended-Gestures](https://github.com/SmartToolFactory/Compose-Extended-Gestures) | Detect when users press, drag and release an element in Compose. | Check whether consuming touch events prevents the surrounding list from scrolling. | Apache-2.0<br>2024-06-18 |
| [google/Accessibility-Test-Framework-for-Android](https://github.com/google/Accessibility-Test-Framework-for-Android) | Automate accessibility checks on Android views and accessibility nodes. | Manually check whether each description explains what the control does. | Apache-2.0<br>2024-04-03 |

<a name="s04"></a>

## 04 · Local storage

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/architecture-components-samples](https://github.com/android/architecture-components-samples)<br>⚠ Archived | Study how PersistenceMigrationsSample preserves records when the Room schema changes. | Test migrations from every database version your app still supports. | Apache-2.0<br>2024-12-06 |
| [sqldelight/sqldelight](https://github.com/sqldelight/sqldelight) | Write SQL queries and generate Kotlin functions with types derived from the schema. | Choose SQLDelight if your team prefers defining queries directly in SQL files. | Apache-2.0<br>2026-12-18 |
| [requery/sqlite-android](https://github.com/requery/sqlite-android) | Use generated columns even when the device’s SQLite version lacks that feature. | For Room integration, configure RequerySQLiteOpenHelperFactory when building the database. | Apache-2.0<br>2025-10-14 |
| [sqlcipher/sqlcipher-android](https://github.com/sqlcipher/sqlcipher-android) | Encrypt the local Room database to protect sensitive records on disk. | Plan key recovery before allowing users to restore encrypted backups. | ⚠ Review<br>2026-12-15 |
| [objectbox/objectbox-java](https://github.com/objectbox/objectbox-java) | Store objects and find similar items by their vectors entirely on the device. | Measure the vector index size using a realistically sized collection. | Apache-2.0<br>2026-11-17 |
| [Tencent/MMKV](https://github.com/Tencent/MMKV) | Store frequently accessed settings in memory-mapped files using MMKV. | If you need support for 32-bit devices, review the 1.3.x long-term support branch. | ⚠ Review<br>2026-12-18 |
| [russhwolf/multiplatform-settings](https://github.com/russhwolf/multiplatform-settings) | Share preferences logic between Android and iOS from a common Kotlin module. | On Android, choose SharedPreferences for synchronous access or DataStore for asynchronous operations. | Apache-2.0<br>2025-09-07 |
| [android/platform-samples](https://github.com/android/platform-samples) | Query local images with MediaStore and handle partial access to the photo library. | Refresh the list when the app resumes because permissions may have changed. | Apache-2.0<br>2026-12-11 |

<a name="s05"></a>

## 05 · Networking and serialization

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [lysine-dev/okhttp](https://github.com/lysine-dev/okhttp) | Send HTTP requests and reuse connections across calls to the same server. | Close each response body to release resources held by the connection. | Apache-2.0<br>2026-12-19 |
| [lysine-dev/retrofit](https://github.com/lysine-dev/retrofit) | Define REST calls through annotated interfaces and receive typed responses in Kotlin or Java. | Add a converter that supports the response format of your API. | Apache-2.0<br>2026-12-19 |
| [google/volley](https://github.com/google/volley) | Queue small HTTP requests and cancel them by tag when the screen closes. | Volley holds responses in memory, so avoid using it for large downloads. | Apache-2.0<br>2026-08-27 |
| [ktorio/ktor](https://github.com/ktorio/ktor) | Share a coroutine-based HTTP client across Android and other Kotlin platforms. | Choose a compatible engine for each platform and check whether it supports the features you need. | Apache-2.0<br>2026-12-18 |
| [apollographql/apollo-kotlin](https://github.com/apollographql/apollo-kotlin) | Generate Kotlin models for the fields you select in each GraphQL query. | Update the local schema before compiling queries that use new fields. | MIT<br>2026-12-08 |
| [square/moshi](https://github.com/square/moshi) | Convert JSON responses into Kotlin objects and customize type handling with adapters. | For Kotlin classes, configure adapter generation or add the reflection adapter. | Apache-2.0<br>2026-12-14 |
| [Kotlin/kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization) | Serialize shared Kotlin models to JSON without relying on reflection. | Use matching versions of Kotlin and the serialization compiler plugin. | Apache-2.0<br>2026-12-18 |
| [protocolbuffers/protobuf](https://github.com/protocolbuffers/protobuf) | Define binary messages using schemas shared between Android and services written in other languages. | Reserve deleted field numbers to prevent accidental reuse in future messages. | ⚠ Review<br>2026-12-19 |
| [square/wire](https://github.com/square/wire) | Generate Kotlin or Java models from Protocol Buffers schemas. | Limit generation to the types your app uses when sharing large schemas. | Apache-2.0<br>2026-12-18 |
| [grpc/grpc-java](https://github.com/grpc/grpc-java) | Call gRPC services from Android using Java clients generated from proto files. | On Android, choose the OkHttp transport and the lightweight Protobuf runtime. | Apache-2.0<br>2026-12-18 |
| [grpc/grpc-kotlin](https://github.com/grpc/grpc-kotlin) | Make gRPC calls with suspend functions and receive message streams through Flow. | Also configure generation of the Java message classes used by the Kotlin client. | Apache-2.0<br>2025-12-19 |

<a name="s06"></a>

## 06 · Graphics and physics

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [KhronosGroup/Vulkan-Samples](https://github.com/KhronosGroup/Vulkan-Samples) | Compare latency as you vary the number of swapchain images on Android. | Check the surface limits before choosing how many images to request. | Apache-2.0<br>2026-12-14 |
| [SaschaWillems/Vulkan](https://github.com/SaschaWillems/Vulkan) | Study how to draw hundreds of repeated objects using Vulkan instancing in C++. | Check which extensions each sample requires before testing it on low-end phones. | MIT<br>2026-11-26 |
| [GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator) | Group buffers and textures into memory blocks to reduce direct Vulkan allocations. | The API supports C, but you must compile the implementation as C++ with the NDK. | MIT<br>2026-10-26 |
| [zeux/volk](https://github.com/zeux/volk) | Load Vulkan functions at runtime to check availability when the game starts. | Prepare a fallback rendering path if loader initialization fails on Android. | MIT<br>2026-12-18 |
| [KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software) | Convert textures to KTX2 with Basis Universal to ship the same assets across mobile GPUs. | Choose a target format supported by the GPU and measure transcoding time. | ⚠ Review<br>2026-12-18 |
| [google/agi](https://github.com/google/agi) | Inspect draw calls and resources from a Vulkan frame captured on Android. | Check device and driver support before planning measurements with GPU counters. | Apache-2.0<br>2026-04-13 |
| [g-truc/glm](https://github.com/g-truc/glm) | Compute camera and projection matrices in C++ using operations similar to GLSL. | For Vulkan, enable GLM_FORCE_DEPTH_ZERO_TO_ONE before including GLM when using the default projection function. | ⚠ Review<br>2026-04-07 |
| [recp/cglm](https://github.com/recp/cglm) | Compute quaternion rotations and transform vectors in native C code. | Observe matrix and vector alignment requirements when using SIMD functions. | MIT<br>2026-10-26 |
| [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) | Simulate vehicles and rigid bodies in 3D scenes with parallel collision detection. | Configure C++17 in the NDK and measure thread overhead on lower-end phones. | MIT<br>2026-12-16 |
| [erincatto/box2d](https://github.com/erincatto/box2d) | Simulate jumps, moving platforms and contacts between bodies in side-scrolling games. | Define a conversion between meters and pixels to keep physical dimensions within suitable ranges. | MIT<br>2026-12-19 |
| [bulletphysics/bullet3](https://github.com/bulletphysics/bullet3) | Combine rigid and soft bodies to simulate objects colliding with cloth in 3D. | Adjust cloth mesh density based on performance on the target phone. | ⚠ Review<br>2026-10-09 |

<a name="s07"></a>

## 07 · Audio, images and video

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [google/oboe](https://github.com/google/oboe) | Generate low-latency audio when users tap the keys of a virtual piano. | The library is written in C++ and requires Android NDK integration. | Apache-2.0<br>2026-12-18 |
| [JorenSix/TarsosDSP](https://github.com/JorenSix/TarsosDSP) | Detect a guitar string’s fundamental frequency with the YIN algorithm to build a tuner. | Review the GPLv3 license obligations before distributing your app. | GPL-3.0<br>2026-06-18 |
| [massoudss/waveformSeekBar](https://github.com/massoudss/waveformSeekBar) | Let users seek through a voice message by dragging across its waveform. | Supply amplitude samples directly or add the Amplitude library to extract them from files. | ⚠ Review<br>2024-01-16 |
| [coil-kt/coil](https://github.com/coil-kt/coil) | Load album covers from web URLs with AsyncImage in Jetpack Compose. | In Coil 3, add a networking module such as coil-network-okhttp to download images. | Apache-2.0<br>2026-12-19 |
| [bumptech/glide](https://github.com/bumptech/glide) | Display video thumbnails and animated GIFs in a fast-scrolling gallery. | If you already use OkHttp, add its integration so Glide can reuse your client. | ⚠ Review<br>2026-12-19 |
| [meta/fresco](https://github.com/meta/fresco) | Display local and remote images alongside animated WebP files in a chat. | Check that your app targets a minimum Android API level of 23. | MIT<br>2026-12-18 |
| [panpf/sketch](https://github.com/panpf/sketch) | Load photos using their EXIF orientation and pause downloads while scrolling through the gallery. | Choose the UI module according to whether you use Compose Multiplatform or Android Views. | Apache-2.0<br>2026-10-29 |
| [davemorrissey/subsampling-scale-image-view](https://github.com/davemorrissey/subsampling-scale-image-view) | Let users zoom into large floor plans by loading only visible image regions. | For AndroidX projects, use the dedicated artifact whose name ends in -androidx. | Apache-2.0<br>2024-04-22 |
| [androidx/media](https://github.com/androidx/media) | Play audio and video episodes with ExoPlayer and provide lock screen controls. | Add media3-session for external controls and use the same version across all modules. | Apache-2.0<br>2026-12-19 |
| [PierfrancescoSoffritti/android-youtube-player](https://github.com/PierfrancescoSoffritti/android-youtube-player) | Embed YouTube videos in the lessons of an Android learning app. | The player uses YouTube’s IFrame API inside a WebView and requires an internet connection. | MIT<br>2026-11-13 |
| [CarGuo/GSYVideoPlayer](https://github.com/CarGuo/GSYVideoPlayer) | Play consecutive videos in a list and adjust the display when the device rotates. | The selected playback engine determines the caching implementation and Media3 uses SimpleCache. | Apache-2.0<br>2026-12-16 |

<a name="s08"></a>

## 08 · Testing

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/testing-samples](https://github.com/android/testing-samples) | Learn how to test lists and fragments with runnable Espresso examples. | Choose the sample that matches the component you want to test. | Apache-2.0<br>2025-07-18 |
| [android/android-test](https://github.com/android/android-test) | Run instrumented tests with AndroidJUnitRunner and verify user interactions with Espresso. | Set aside an emulator or device to run instrumented tests. | Apache-2.0<br>2026-12-18 |
| [robolectric/robolectric](https://github.com/robolectric/robolectric) | Test Android components on a local JVM without starting an emulator. | Verify behavior that depends on hardware using physical devices. | ⚠ Review<br>2026-12-19 |
| [mockk/mockk](https://github.com/mockk/mockk) | Mock Kotlin dependencies and verify calls to suspending functions. | Use mockk-android for instrumented tests and mockk-jvm for local tests. | Apache-2.0<br>2026-12-18 |
| [cashapp/turbine](https://github.com/cashapp/turbine) | Check the order of values emitted by a Kotlin Flow and detect errors. | If the flow never completes, cancel collection after checking the expected values. | Apache-2.0<br>2026-12-15 |
| [cashapp/paparazzi](https://github.com/cashapp/paparazzi) | Render screenshots of Views and Compose components without starting an emulator. | Fix the theme and device configuration to keep comparisons reproducible. | Apache-2.0<br>2026-12-19 |
| [takahirom/roborazzi](https://github.com/takahirom/roborazzi) | Capture UI states during Robolectric integration tests and compare the images. | Enable Robolectric native graphics to capture Android screens on the JVM. | Apache-2.0<br>2026-12-19 |
| [pedrovgs/Shot](https://github.com/pedrovgs/Shot) | Compare screenshots from instrumented tests against reference images using Gradle tasks. | Use the same screen density when recording and verifying reference images. | Apache-2.0<br>2026-01-16 |
| [KasperskyLab/Kaspresso](https://github.com/KasperskyLab/Kaspresso) | Combine Espresso and UI Automator to test app screens and system dialogs. | Limit retries so that delays in the user interface remain visible. | Apache-2.0<br>2026-10-13 |
| [mobile-dev-inc/Maestro](https://github.com/mobile-dev-inc/Maestro) | Describe a sign-in flow in YAML and run it on Android. | Prefer stable identifiers when button labels change across languages. | Apache-2.0<br>2026-12-18 |
| [appium/appium-uiautomator2-driver](https://github.com/appium/appium-uiautomator2-driver) | Automate native and hybrid Android apps from Appium clients using UI Automator. | Check which driver version your Appium server supports before upgrading. | Apache-2.0<br>2026-12-18 |
| [google/android-emulator-container-scripts](https://github.com/google/android-emulator-container-scripts) | Prepare Docker containers with Android emulators to run tests in continuous integration. | Check that the Linux host allows access to KVM from inside the container. | Apache-2.0<br>2026-10-06 |

<a name="s09"></a>

## 09 · Gradle and static analysis

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [detekt/detekt](https://github.com/detekt/detekt) | Detect overly complex functions and other maintainability issues in Kotlin code. | Use a baseline to catch new issues while fixing existing ones. | Apache-2.0<br>2026-12-19 |
| [ktlint/ktlint](https://github.com/ktlint/ktlint) | Check Kotlin files for style violations and automatically fix formatting errors. | Share preferences in .editorconfig so the whole team uses the same rules. | MIT<br>2026-12-19 |
| [JLLeitschuh/ktlint-gradle](https://github.com/JLLeitschuh/ktlint-gradle) | Run ktlint checks and formatting directly from Gradle tasks. | Exclude generated files so the formatter skips code that will be regenerated. | MIT<br>2026-12-15 |
| [diffplug/spotless](https://github.com/diffplug/spotless) | Apply consistent formatting to Java files, Kotlin files and Gradle scripts. | Limit formatting to files changed since a Git reference to simplify review. | Apache-2.0<br>2026-12-18 |
| [mrmans0n/compose-rules](https://github.com/mrmans0n/compose-rules) | Check naming conventions and modifier usage in Jetpack Compose functions. | Choose either the detekt or ktlint integration to avoid duplicate warnings. | Apache-2.0<br>2026-12-17 |
| [slackhq/compose-lints](https://github.com/slackhq/compose-lints) | Detect design issues in Compose APIs through Android Lint. | Check which rules match team conventions before treating warnings as errors. | Apache-2.0<br>2026-12-18 |
| [ben-manes/gradle-versions-plugin](https://github.com/ben-manes/gradle-versions-plugin) | Find out which dependencies and Gradle plugins have newer versions available. | Configure version filters to exclude prereleases from the report. | Apache-2.0<br>2026-11-21 |
| [autonomousapps/dependency-analysis-gradle-plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) | Identify unused dependencies and see when to switch from api to implementation. | Check for reflective usage before removing a dependency that appears unnecessary. | Apache-2.0<br>2026-12-18 |
| [dropbox/dependency-guard](https://github.com/dropbox/dependency-guard) | Compare each variant’s resolved dependencies against a baseline list. | Review new transitive dependencies before updating the baseline list. | Apache-2.0<br>2026-06-26 |
| [slackhq/keeper](https://github.com/slackhq/keeper) | Generate R8 keep rules from references in androidTest sources. | Use it when instrumented tests need access to code R8 might remove. | Apache-2.0<br>2026-06-02 |
| [runningcode/gradle-doctor](https://github.com/runningcode/gradle-doctor) | Detect Gradle configuration problems such as a missing JAVA_HOME environment variable. | Decide which environment issues should stop the build and which warrant only a warning. | Apache-2.0<br>2026-12-15 |

<a name="s10"></a>

## 10 · CI and distribution

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [actions/setup-java](https://github.com/actions/setup-java) | Install the JDK Gradle needs to build the Android app in GitHub Actions. | Choose a version compatible with both Gradle and the Android Gradle Plugin. | MIT<br>2026-12-19 |
| [android-actions/setup-android](https://github.com/android-actions/setup-android) | Set up the Android SDK and add adb and sdkmanager to the executable search path. | Check whether your team allows automatic acceptance of SDK licenses. | MIT<br>2026-12-05 |
| [gradle/actions](https://github.com/gradle/actions) | Reuse the Gradle cache across Android builds in GitHub Actions. | Disable Gradle caching in setup-java if setup-gradle already manages it. | ⚠ Review<br>2026-12-19 |
| [ReactiveCircus/android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner) | Run instrumentation tests on emulators across Android versions using a GitHub Actions matrix. | On Linux, check KVM access to enable emulator hardware acceleration. | Apache-2.0<br>2026-12-16 |
| [google/bundletool](https://github.com/google/bundletool) | Generate APKs from an Android App Bundle to test installation locally. | Use the device configuration to reproduce which APKs Google Play would deliver. | Apache-2.0<br>2025-12-15 |
| [r0adkll/sign-android-release](https://github.com/r0adkll/sign-android-release) | Sign APK or AAB files in GitHub Actions before distribution. | Store the key and passwords as secrets because Base64 provides no encryption. | MIT<br>2026-05-20 |
| [actions/upload-artifact](https://github.com/actions/upload-artifact) | Save APKs and test reports for download from the GitHub Actions run. | Include the variant in each artifact name to prevent conflicts between parallel builds. | MIT<br>2026-10-07 |
| [wzieba/Firebase-Distribution-Github-Action](https://github.com/wzieba/Firebase-Distribution-Github-Action) | Distribute Android builds to tester groups through Firebase App Distribution. | Use service account credentials because Firebase has deprecated the legacy access token. | MIT<br>2025-03-28 |
| [r0adkll/upload-google-play](https://github.com/r0adkll/upload-google-play) | Upload a signed AAB to the Google Play internal testing track from GitHub Actions. | Verify that the service account can publish to the selected track. | MIT<br>2026-12-16 |
| [Triple-T/gradle-play-publisher](https://github.com/Triple-T/gradle-play-publisher) | Publish Google Play listings and promote releases between tracks using Gradle tasks. | The project is in maintenance mode and accepts pull requests but ignores issue reports. | MIT<br>2026-11-12 |
| [fastlane/fastlane](https://github.com/fastlane/fastlane) | Automate screenshot capture and Android releases on Google Play. | Pin Ruby dependency versions with Bundler to reproduce the release environment. | MIT<br>2026-12-19 |

<a name="s11"></a>

## 11 · Performance and diagnostics

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/performance-samples](https://github.com/android/performance-samples) | Measure startup and list scrolling performance with the Macrobenchmark samples. | Adapt the journeys to your app and compare versions on the same physical device. | Apache-2.0<br>2026-12-19 |
| [google/perfetto](https://github.com/google/perfetto) | Query system traces with SQL to identify which threads occupy the CPU during startup. | Enable scheduler events before recording to distinguish wait time from execution time. | Apache-2.0<br>2026-12-19 |
| [square/leakcanary](https://github.com/square/leakcanary) | Identify which references keep an activity in memory after destruction. | Keep analysis in debug builds because heap dumps can pause the app. | Apache-2.0<br>2026-12-18 |
| [square/curtains](https://github.com/square/curtains) | Log touch events across activities and dialogs to investigate apparently missed interactions. | Avoid expensive work inside interceptors so measurement does not delay touch events. | Apache-2.0<br>2026-12-08 |
| [square/papa](https://github.com/square/papa) | Collect app launch events with PapaEventListener to measure performance in production. | Square warns that the API may change at any time. | Apache-2.0<br>2026-12-18 |
| [ChuckerTeam/chucker](https://github.com/ChuckerTeam/chucker) | Inspect OkHttp requests and responses directly on the device while debugging. | Use the no-op variant in production and redact authorization headers during testing. | Apache-2.0<br>2026-12-18 |
| [JakeWharton/timber](https://github.com/JakeWharton/timber) | Send messages to Logcat during development and route errors elsewhere in production. | Install a Tree at app startup so messages reach their destination. | Apache-2.0<br>2026-12-19 |
| [open-telemetry/opentelemetry-android](https://github.com/open-telemetry/opentelemetry-android) | Automatically instrument the app to monitor performance during real user sessions. | Configure an exporter and telemetry destination before checking that data arrives. | Apache-2.0<br>2026-12-19 |
| [DataDog/dd-sdk-android](https://github.com/DataDog/dd-sdk-android) | Forward Timber logs to Datadog to investigate errors on Android and Android TV. | Filter debug messages before sending them to control data volume. | Apache-2.0<br>2026-12-19 |
| [getsentry/sentry-java](https://github.com/getsentry/sentry-java) | Correlate Android exceptions with performance traces in Sentry to investigate slow operations. | Upload R8 mapping files for each release to interpret obfuscated stack traces. | MIT<br>2026-12-18 |
| [bugsnag/bugsnag-android](https://github.com/bugsnag/bugsnag-android) | Reconstruct the steps leading up to a crash using events recorded by BugSnag. | Review events for personal data before attaching them to reports. | ⚠ Review<br>2026-12-17 |
| [ACRA/acra](https://github.com/ACRA/acra) | Customize Android crash reports and send them to your own server over HTTP. | If you host the receiver, you must manage report storage and retrieval. | Apache-2.0<br>2026-12-18 |

<a name="s12"></a>

## 12 · Game services and billing

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [playgameservices/android-basic-samples](https://github.com/playgameservices/android-basic-samples)<br>⚠ Archived | Explore how to save games with Snapshots and submit scores from an Android game. | To test TypeANumber, create achievements and leaderboards and configure their identifiers. | Apache-2.0<br>2021-10-05 |
| [playgameservices/play-games-plugin-for-unity](https://github.com/playgameservices/play-games-plugin-for-unity) | Unlock achievements and display Google Play Games leaderboards from Unity. | If you use ProGuard, include the plugin rules before testing your release build. | ⚠ Review<br>2026-12-04 |
| [heroiclabs/nakama-java](https://github.com/heroiclabs/nakama-java) | Connect a Java Android game to Nakama to find opponents and manage real-time matches. | You need a Nakama server and the INTERNET permission in your Android manifest. | Apache-2.0<br>2024-12-02 |
| [heroiclabs/nakama-unity](https://github.com/heroiclabs/nakama-unity) | Add player groups, chat and matchmaking to a multiplayer Unity game. | If the server must validate moves, implement the match rules there. | ⚠ Review<br>2026-11-08 |
| [PlayFab/UnitySDK](https://github.com/PlayFab/UnitySDK) | Use PlayFab from Unity to sign players in and store their progress. | Configure the title ID and keep secret keys out of the shipped game. | Apache-2.0<br>2026-12-11 |
| [firebase/firebase-android-sdk](https://github.com/firebase/firebase-android-sdk) | Sync player profiles with Firestore and tune difficulty through Remote Config. | The repository excludes the source code for Firebase Authentication and Google Analytics. | Apache-2.0<br>2026-12-18 |
| [firebase/quickstart-android](https://github.com/firebase/quickstart-android) | Test Firebase samples in Android Studio before integrating notifications or databases. | Register each sample app with its application ID and download the corresponding configuration file. | Apache-2.0<br>2026-12-10 |
| [RevenueCat/purchases-android](https://github.com/RevenueCat/purchases-android) | Manage Google Play subscriptions and check which players have access to premium content. | The SDK requires Android 6 and the built-in paywalls require Android 7 or later. | MIT<br>2026-12-18 |
| [godot-sdk-integrations/godot-google-play-billing](https://github.com/godot-sdk-integrations/godot-google-play-billing) | Sell virtual currency and unlock levels through Google Play purchases in Godot. | Use the main development branch with Godot 4.2 or later and check branch 1.x for older versions. | MIT<br>2026-09-25 |
| [google/play-asset-delivery-unity](https://github.com/google/play-asset-delivery-unity) | Distribute Unity maps and textures through downloadable Google Play asset packs. | If you offer maps on demand, check that downloads have finished before loading them. | ⚠ Review<br>2025-04-03 |
| [google/play-in-app-updates-unity](https://github.com/google/play-in-app-updates-unity) | Notify players from Unity when a Google Play update becomes available. | Choose flexible updates for optional changes and immediate updates when older versions prevent online play. | ⚠ Review<br>2025-02-05 |

<a name="s13"></a>

## 13 · Art, levels and sound

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [mapeditor/tiled](https://github.com/mapeditor/tiled) | Design tile maps and mark collisions, portals and spawn points on object layers. | Before choosing TMX or JSON, check which formats and layers your importer supports. | ⚠ Review<br>2026-12-17 |
| [deepnight/ldtk](https://github.com/deepnight/ldtk) | Define entities with custom fields and generate terrain automatically using tile placement rules. | If you load levels separately, include each external level file in the Android package. | MIT<br>2026-11-24 |
| [aseprite/aseprite](https://github.com/aseprite/aseprite) | Animate characters frame by frame and export sprite sheets with tags for each move. | Check the Aseprite license before redistributing a build of the editor. | ⚠ Review<br>2026-12-17 |
| [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Draw tiles and preview repeating patterns to spot visible seams in backgrounds. | To preserve crisp pixel art edges, test nearest-neighbor filtering on Android. | MIT<br>2026-12-18 |
| [blender/blender](https://github.com/blender/blender) | Model low-poly characters, build skeletons and animate walk cycles. | Check how bones and materials affect rendering time on the device. | ⚠ Review<br>2026-12-19 |
| [KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO) | Export animated Blender scenes as GLB files for loading into the game. | Bake procedural materials into textures when glTF cannot represent their nodes. | Apache-2.0<br>2026-12-16 |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | Automate resource deduplication and texture resizing in glTF models. | Check which extensions the Android loader supports before enabling compression. | MIT<br>2026-12-18 |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | Generate simplified meshes to render distant objects with fewer triangles. | Inspect silhouettes and texture seams before choosing how aggressively to simplify meshes. | MIT<br>2026-12-13 |
| [BinomialLLC/basis_universal](https://github.com/BinomialLLC/basis_universal) | Compress textures once and transcode them to a format supported by each device’s GPU. | Compare ETC1S and UASTC for download size, visual quality and loading time. | Apache-2.0<br>2026-12-07 |
| [audacity/audacity](https://github.com/audacity/audacity) | Trim recordings, remove background noise and adjust dialogue volume. | Listen through phone speakers to check whether dialogue remains clear over the music. | ⚠ Review<br>2026-12-18 |
| [LMMS/lmms](https://github.com/LMMS/lmms) | Compose pattern-based music and export separate loops for exploration and combat. | Test the loop with the final codec to catch gaps between repetitions. | GPL-2.0<br>2026-12-18 |
| [chr15m/jsfxr](https://github.com/chr15m/jsfxr) | Generate retro jump, laser and coin sounds by adjusting pitch and envelope settings. | Export effects as WAV files to avoid adding a JavaScript dependency on Android. | Unlicense<br>2026-05-05 |

<a name="s14"></a>

## 14 · Kotlin, state and navigation

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [google/dagger](https://github.com/google/dagger) | Inject dependencies into activities and view models with Hilt. | Choose which component should retain each instance across screen rotations. | Apache-2.0<br>2026-12-19 |
| [InsertKoinIO/koin](https://github.com/InsertKoinIO/koin) | Define Kotlin modules to supply shared services and create view models. | Enable the compiler plugin to catch missing dependencies at build time. | Apache-2.0<br>2026-12-18 |
| [evant/kotlin-inject](https://github.com/evant/kotlin-inject) | Generate component implementations that construct objects from their dependencies. | Configure KSP and decide which instances should live as long as their component. | Apache-2.0<br>2026-01-07 |
| [Kotlin/kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) | Run tasks in parallel and combine their results using Kotlin coroutines. | Tie each task to the appropriate lifecycle to cancel unnecessary work. | Apache-2.0<br>2026-12-18 |
| [ReactiveCircus/FlowBinding](https://github.com/ReactiveCircus/FlowBinding) | Convert clicks and text changes into Kotlin flows for event filtering. | Use it with traditional Android views and cancel collection when the view is destroyed. | Apache-2.0<br>2023-03-09 |
| [cashapp/molecule](https://github.com/cashapp/molecule) | Combine data in Compose functions that produce a StateFlow for the screen. | Choose immediate recomposition when the context lacks a frame clock. | Apache-2.0<br>2026-12-15 |
| [orbit-mvi/orbit-mvi](https://github.com/orbit-mvi/orbit-mvi) | Process actions in a ViewModel and emit one-off effects such as user notifications. | Decide which information should survive screen recreation and keep it in state. | Apache-2.0<br>2026-08-31 |
| [arkivanov/MVIKotlin](https://github.com/arkivanov/MVIKotlin) | Centralize feature state in a Store and replay its changes during debugging. | Define the scope of each Store and choose a separate approach to navigation. | Apache-2.0<br>2026-11-01 |
| [arkivanov/Decompose](https://github.com/arkivanov/Decompose) | Organize screens into components with independent lifecycles and nested navigation. | Decide which parent component controls each section’s navigation stack. | Apache-2.0<br>2026-12-19 |
| [adrielcafe/voyager](https://github.com/adrielcafe/voyager) | Manage a stack of Compose screens inside a single activity. | Decide whether each ScreenModel belongs to one screen or is shared through the navigator. | MIT<br>2026-06-06 |
| [slackhq/circuit](https://github.com/slackhq/circuit) | Separate presentation logic for each Compose screen from the code that renders the interface. | Define the state the presenter exposes and the events the interface can send back. | Apache-2.0<br>2026-12-19 |

<a name="s15"></a>

## 15 · Privacy and identity

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/identity-samples](https://github.com/android/identity-samples) | Compare how Credential Manager offers passkeys, passwords and Sign in with Google. | Configure your server to verify passkeys on your own domain. | Apache-2.0<br>2026-11-03 |
| [openid/AppAuth-Android](https://github.com/openid/AppAuth-Android) | Sign users in with OpenID Connect through a browser tab without collecting passwords inside the app. | Register the same redirect URI with the identity provider and in the app. | Apache-2.0<br>2026-03-22 |
| [google/accompanist](https://github.com/google/accompanist) | Update the Jetpack Compose interface based on whether the user granted camera access. | Request permission on a button tap to avoid repeated prompts during recomposition. | Apache-2.0<br>2025-08-18 |
| [permissions-dispatcher/PermissionsDispatcher](https://github.com/permissions-dispatcher/PermissionsDispatcher) | Use annotations to separate the permission rationale from the response to a denial. | In Kotlin, choose between KTX extensions and annotation processing with kapt. | Apache-2.0<br>2023-11-10 |
| [auth0/Auth0.Android](https://github.com/auth0/Auth0.Android) | Store Auth0 credentials and automatically renew expired access tokens. | To renew sessions without user interaction, request offline access and retain the refresh token. | MIT<br>2026-12-18 |
| [bitwarden/android](https://github.com/bitwarden/android) | Study how a password manager integrates autofill and biometric unlocking on Android. | Use the app as a reference and adapt the flow to your own unlocking rules. | GPL-3.0<br>2026-12-19 |
| [duckduckgo/Android](https://github.com/duckduckgo/Android) | Examine how the browser lets users clear history and browsing data from the main interface. | Initialize the Git submodules before building the browser to explore these controls. | Apache-2.0<br>2026-12-19 |

<a name="s16"></a>

## 16 · Hardware and form factors

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/camera-samples](https://github.com/android/camera-samples) | Compare how CameraX and Camera2 implement camera previews and photo capture. | Check each camera’s capabilities before offering manual controls to users. | ⚠ Review<br>2026-11-03 |
| [phyphox/phyphox-android](https://github.com/phyphox/phyphox-android) | Study how to record and plot phone acceleration during physics experiments. | Review GPL obligations before redistributing a modified version of the app. | GPL-3.0<br>2026-12-14 |
| [googlemaps/android-maps-compose](https://github.com/googlemaps/android-maps-compose) | Embed interactive maps in Compose and synchronize the camera position with the UI. | Configure a Maps SDK for Android key and enable billing for the project. | Apache-2.0<br>2026-12-19 |
| [googlemaps/android-maps-utils](https://github.com/googlemaps/android-maps-utils) | Cluster nearby markers and generate heatmaps from geographic coordinates. | Use clusters to count locations and heatmaps to compare densities. | Apache-2.0<br>2026-12-18 |
| [nordicsemi/Android-BLE-Library](https://github.com/nordicsemi/Android-BLE-Library) | Queue GATT reads and writes to communicate with Bluetooth LE peripherals. | Discovering nearby devices requires the Android scanning API or a separate scanner library. | BSD-3-Clause<br>2026-12-18 |
| [nordicsemi/Android-Scanner-Compat-Library](https://github.com/nordicsemi/Android-Scanner-Compat-Library) | Filter Bluetooth LE advertisements and receive batched results across Android versions. | Measure battery use when the library emulates advertisement filtering in software. | BSD-3-Clause<br>2026-12-12 |
| [google-ar/arcore-android-sdk](https://github.com/google-ar/arcore-android-sdk) | Detect surfaces and place virtual objects that stay anchored as the phone moves. | Check for ARCore support before enabling the augmented reality experience. | ⚠ Review<br>2026-12-08 |
| [android/wear-os-samples](https://github.com/android/wear-os-samples) | Exchange data between a Wear OS watch and a phone using Data Layer. | Test synchronization on paired devices and check what happens when the connection drops. | Apache-2.0<br>2026-12-19 |
| [android/health-samples](https://github.com/android/health-samples) | Collect activity metrics from a watch and explore sharing records through Health Connect. | Choose Health Services for watch measurements and Health Connect to exchange records between apps. | Apache-2.0<br>2026-12-18 |
| [android/tv-samples](https://github.com/android/tv-samples) | Build a video catalog with remote control navigation using JetStreamCompose as a reference. | Verify that focus stays visible when moving between rows with the directional pad. | Apache-2.0<br>2026-11-18 |
| [android/car-samples](https://github.com/android/car-samples) | Explore how to display charging stations using Car App Library templates. | Distinguish phone projection through Android Auto from running locally on Android Automotive OS. | Apache-2.0<br>2026-06-03 |

<a name="s17"></a>

## 17 · On-device AI

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [google-ai-edge/gallery](https://github.com/google-ai-edge/gallery) | Compare generative models on your Android phone using the same prompts and images. | Download models before going offline and check how much storage they use. | Apache-2.0<br>2026-12-18 |
| [google-ai-edge/LiteRT](https://github.com/google-ai-edge/LiteRT) | Integrate a segmentation model to separate image backgrounds in real time. | Measure latency on each device before choosing between CPU and GPU. | Apache-2.0<br>2026-12-19 |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | Extract hand landmarks to control an Android interface with finger movements. | Convert model coordinates to screen coordinates before drawing the landmarks. | Apache-2.0<br>2026-12-18 |
| [google-ai-edge/mediapipe-samples](https://github.com/google-ai-edge/mediapipe-samples) | Test gesture recognition with CameraX and display results over the video feed. | Tune confidence thresholds using representative recordings to reduce false detections. | Apache-2.0<br>2026-12-19 |
| [pytorch/executorch](https://github.com/pytorch/executorch) | Run exported PyTorch models on Android using the project’s integration libraries. | Check that the selected backend supports the model’s operations before shipping the app. | ⚠ Review<br>2026-12-19 |
| [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm) | Compile language models to generate responses locally in an Android app with MLCEngine. | Check Vulkan compatibility and measure memory usage during long conversations. | Apache-2.0<br>2026-12-12 |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Transcribe recordings on Android without sending audio to a server. | Start with the tiny or base models and preserve the sample’s directory structure. | MIT<br>2026-12-11 |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Generate live captions from an Android device’s microphone without an internet connection. | Choose a model that supports streaming recognition and covers your target languages. | Apache-2.0<br>2026-12-19 |
| [alphacep/vosk-android-demo](https://github.com/alphacep/vosk-android-demo) | Try offline speech recognition and speaker identification on Android. | Use an acoustic model for the target language and test voices with different accents. | Apache-2.0<br>2025-12-08 |

<a name="s18"></a>

## 18 · Development tools

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy) | Mirror your phone screen on a computer and control the app with a keyboard and mouse. | Audio forwarding requires a device running Android 11 or later. | Apache-2.0<br>2026-12-18 |
| [Genymobile/gnirehtet](https://github.com/Genymobile/gnirehtet) | Share your computer’s internet connection with an Android phone over ADB. | The project only addresses major issues and supports IPv4 traffic. | Apache-2.0<br>2024-08-11 |
| [yume-chan/ya-webadb](https://github.com/yume-chan/ya-webadb) | Add ADB commands to a web tool using a TypeScript client. | Connecting devices over USB requires a browser that supports WebUSB. | MIT<br>2026-12-17 |
| [pbreault/adb-idea](https://github.com/pbreault/adb-idea) | Restart the app or clear its data from the Android Studio menu. | Choose restart without clearing data to keep the user signed in. | Apache-2.0<br>2026-05-11 |
| [AndroidIDEOfficial/AndroidIDE](https://github.com/AndroidIDEOfficial/AndroidIDE)<br>⚠ Archived | Edit and build Android apps on your phone with a visual attribute editor. | The project is no longer maintained, so check compatibility with your SDK. | GPL-3.0<br>2024-10-18 |
| [Sketchware-Pro/Sketchware-Pro](https://github.com/Sketchware-Pro/Sketchware-Pro) | Design screens and program Android app logic with visual blocks on your phone. | It suits prototyping when you prefer connecting blocks on a touchscreen. | ⚠ Review<br>2026-12-19 |
| [airbnb/Showkase](https://github.com/airbnb/Showkase) | Generate a browsable catalog of Jetpack Compose components, colors and typography styles. | Supply sample data through PreviewParameter for components that require arguments. | Apache-2.0<br>2026-10-26 |
| [google/android-classyshark](https://github.com/google/android-classyshark)<br>⚠ Archived | Browse classes and dependencies in an APK without opening the original project. | Use it to inspect compiled contents when only the distributed package is available. | Apache-2.0<br>2023-05-19 |
| [crowdin/android-studio-plugin](https://github.com/crowdin/android-studio-plugin) | Upload new strings to Crowdin and download translations from Android Studio. | You need access to the Crowdin project to synchronize resource files. | MIT<br>2026-11-27 |
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | Coordinate Android strings.xml translations with your team in a browser. | Choose between managing your own instance and using Weblate’s hosted service. | GPL-3.0<br>2026-12-19 |

<a name="s19"></a>

## 19 · Agents and specifications

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [android/skills](https://github.com/android/skills) | Install r8-analyzer to help the agent investigate R8 optimization issues on Android. | Name the skill during installation because the default command only installs android-cli. | Apache-2.0<br>2026-12-17 |
| [agentsmd/agents.md](https://github.com/agentsmd/agents.md) | Document the project’s Gradle commands and Kotlin conventions in AGENTS.md. | Check that your assistant reads the instructions specific to each module. | MIT<br>2026-09-10 |
| [github/spec-kit](https://github.com/github/spec-kit) | Turn requirements for a Compose screen into a specification, a plan and tasks. | Review acceptance criteria before the agent generates the tasks. | MIT<br>2026-12-17 |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | Describe navigation changes in an existing app through a proposal and specification deltas. | Before archiving the change, verify that tests cover the new behavior. | MIT<br>2026-12-19 |
| [obra/superpowers](https://github.com/obra/superpowers) | Guide the agent from designing a ViewModel through implementing it with test-driven development. | Reserve the full process for changes that warrant an upfront design review. | MIT<br>2026-12-18 |
| [openai/codex](https://github.com/openai/codex) | Ask Codex to reproduce a Gradle failure and test a fix from the terminal. | Check that the agent’s environment can access the JDK and Android SDK. | Apache-2.0<br>2026-12-19 |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | Refactor related Kotlin classes from the terminal and review the changes in Git. | Limit the files in the conversation to manage the model’s context usage. | Apache-2.0<br>2026-05-22 |
| [mobile-next/mobile-mcp](https://github.com/mobile-next/mobile-mcp) | Let an agent walk through the sign-in flow on an Android emulator via MCP. | Use a test account because the agent can interact with the open app. | Apache-2.0<br>2026-12-17 |

<a name="s20"></a>

## 20 · Published games

| Repository | Practical use | Before choosing | License · Last push |
| --- | --- | --- | --- |
| [Anuken/Mindustry](https://github.com/Anuken/Mindustry) | See how a strategy game separates simulation from its Android launcher. | Check Arc dependencies and the build steps for your chosen branch. | GPL-3.0<br>2026-11-18 |
| [00-Evan/shattered-pixel-dungeon](https://github.com/00-Evan/shattered-pixel-dungeon) | Explore how a turn-based game shares its rules across mobile and desktop. | Read the project’s distribution guidelines before publishing a variant. | GPL-3.0<br>2026-12-17 |
| [yairm210/Unciv](https://github.com/yairm210/Unciv) | Examine how to organize configurable strategy rules and translate a complex game interface. | Measure turn processing time with large maps on low-end phones. | MPL-2.0<br>2026-12-13 |
| [supertuxkart/stk-code](https://github.com/supertuxkart/stk-code) | Study how to adapt a 3D racing game to OpenGL ES devices. | Download assets separately and check their licenses before reusing them. | ⚠ Review<br>2026-12-11 |
