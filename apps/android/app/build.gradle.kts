import java.time.LocalDateTime
import java.time.format.DateTimeFormatter

plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.compose)
}

// Firebase's settings file is kept out of this public repo (decision 0010). Without it, as in CI,
// the app still builds and runs, but the daily alert never arrives.
if (file("google-services.json").exists()) {
    apply(plugin = libs.plugins.google.services.get().pluginId)
} else {
    logger.warn("No app/google-services.json, so this build can't get the daily alert.")
}

// The server's address stays out of this public repo too. Without it the app works but never syncs.
val apiUrlFile = rootProject.file("../api-url.txt")
val apiUrl = if (apiUrlFile.exists()) apiUrlFile.readText().trim() else ""
if (apiUrl.isEmpty()) {
    logger.warn("No address in apps/api-url.txt, so this build won't sync. See README.md.")
} else {
    // 10.0.2.2 is how an emulator reaches the computer it runs on.
    require(Regex("(https://|http://10\\.0\\.2\\.2:)[^/\\s\"]+/?").matches(apiUrl)) {
        "apps/api-url.txt must hold only the server's address, starting with https://"
    }
}

android {
    namespace = "org.godsembassy.selah"
    compileSdk {
        version = release(36)
    }
    ndkVersion = "30.0.16248370"

    defaultConfig {
        applicationId = "org.godsembassy.selah.dev"
        minSdk = 26
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"

        buildConfigField("String", "API_URL", "\"$apiUrl\"")

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    buildTypes {
        release {
            optimization {
                enable = true
                packageScope = setOf("androidx.**", "kotlin.**", "kotlinx.**")
            }
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
    buildFeatures {
        compose = true
        buildConfig = true
    }
}

dependencies {
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.activity.compose)
    implementation(libs.androidx.compose.material3)
    implementation(libs.androidx.compose.ui)
    implementation(libs.androidx.compose.ui.graphics)
    implementation(libs.androidx.compose.ui.tooling.preview)
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.lifecycle.runtime.ktx)
    implementation(platform(libs.firebase.bom))
    implementation(libs.firebase.messaging)
    constraints {
        implementation(libs.androidx.fragment) {
            because("Firebase asks for a copy too old for the permission question, and release builds refuse it")
        }
    }
    testImplementation(libs.junit)
    androidTestImplementation(platform(libs.androidx.compose.bom))
    androidTestImplementation(libs.androidx.compose.ui.test.junit4)
    androidTestImplementation(libs.androidx.espresso.core)
    androidTestImplementation(libs.androidx.junit)
    debugImplementation(libs.androidx.compose.ui.test.manifest)
    debugImplementation(libs.androidx.compose.ui.tooling)
    implementation("net.java.dev.jna:jna:5.19.1@aar")
}

// Full path, because Android Studio opened from the Dock doesn't see your terminal's PATH
val cargo = "${System.getProperty("user.home")}/.cargo/bin/cargo"
// apps/android is two folders below the repo root
val repoRoot = rootProject.projectDir.resolve("../..").canonicalFile
// Generated files stay under build/, so Git never sees them
val rustOut = layout.buildDirectory.dir("rustJniLibs").get().asFile.apply { mkdirs() }
val bindingsOut = layout.buildDirectory.dir("generated/uniffi").get().asFile.apply { mkdirs() }

// Builds the Rust core for the four phone CPU types
val cargoNdk = tasks.register<Exec>("cargoNdk") {
    workingDir = repoRoot
    environment("ANDROID_NDK_HOME", androidComponents.sdkComponents.ndkDirectory.get().asFile.absolutePath)
    commandLine(cargo, "ndk",
        "-t", "arm64-v8a", "-t", "armeabi-v7a", "-t", "x86_64", "-t", "x86",
        "-o", rustOut.absolutePath, "build", "--release", "-p", "selah-core")
}

// Generates the Kotlin code that calls the Rust functions
val uniffiBindings = tasks.register<Exec>("uniffiBindings") {
    dependsOn(cargoNdk)
    workingDir = repoRoot
    commandLine(cargo, "run", "-p", "selah-core", "--features", "bindgen", "--bin", "uniffi-bindgen", "--",
        "generate", rustOut.resolve("arm64-v8a/libselah_core.so").absolutePath,
        "--language", "kotlin", "--no-format", "--out-dir", bindingsOut.absolutePath)
}

// Every build runs the Rust steps first
tasks.named("preBuild") { dependsOn(uniffiBindings) }

// Adds the outputs to the app, using androidComponents as #5's design asks
androidComponents {
    onVariants { variant ->
        variant.sources.jniLibs?.addStaticSourceDirectory(rustOut.absolutePath)
        variant.sources.java?.addStaticSourceDirectory(bindingsOut.absolutePath)
    }
}

// Keeps a copy of every APK built here in apps/android/apks/, which Git ignores
// Android Studio's Run button makes a test-only APK that a phone won't install from a file, so skip it
val forStudioRun = providers.gradleProperty("android.injected.testOnly").isPresent
(if (forStudioRun) emptyList() else listOf("Debug", "Release")).forEach { type ->
    // Local values: Gradle's configuration cache refuses a step that reads the script's own
    val keptApks = rootProject.file("apks")
    val built = layout.buildDirectory.dir("outputs/apk/${type.lowercase()}")
    tasks.matching { it.name == "package$type" }.configureEach {
        // doLast runs only when packaging worked, so a failed build copies nothing
        doLast {
            val time = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyy-MM-dd-HHmmss"))
            keptApks.mkdirs()
            built.get().asFile.listFiles().orEmpty()
                .filter { it.extension == "apk" }
                .forEach { it.copyTo(keptApks.resolve("Selah-$time-${it.name}"), overwrite = true) }
        }
    }
}
