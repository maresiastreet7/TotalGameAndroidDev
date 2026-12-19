plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "dev.totalgame.starter"
    compileSdk = 36

    defaultConfig {
        applicationId = "dev.totalgame.starter"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"
    }
    testOptions.unitTests.isIncludeAndroidResources = true
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

kotlin {
    jvmToolchain(21)
    compilerOptions.jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17)
}

dependencies {
    testImplementation("junit:junit:4.13.2")
    testImplementation("org.robolectric:robolectric:4.16.1")
}

// Resolve the API 36 test image through Gradle for proxy and offline builds.
// Gradle gestiona la imagen de prueba de API 36 para usar el proxy y la caché.
val testSdk by configurations.creating {
    isCanBeConsumed = false
    isTransitive = false
}

dependencies {
    testSdk("org.robolectric:android-all-instrumented:16-robolectric-13921718-i7")
}

tasks.withType<Test>().configureEach {
    inputs.files(testSdk)
    doFirst {
        systemProperty("robolectric.dependency.dir", testSdk.singleFile.parent)
    }
}
