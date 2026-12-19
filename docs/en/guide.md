# Workflow guide

[Home](../../README.en.md) · [Español](../es/guide.md) · [Questionnaire](../questionnaire.md) · [Research](research.md)

## 1. Set up the tools you need

| Feature | Requirements |
| --- | --- |
| Local catalog, questionnaire and generation | Python 3.10+ with its standard library. On Windows replace `python3` with `py -3`. |
| Build and tests | JDK 21 with `javac`, Android Platform 36 and Build Tools 35.0.0. The starter specifies Gradle 8.13 via Wrapper, Android Gradle Plugin 8.11.1 and Kotlin 2.2.10. |
| Device verification | Platform Tools and authorized USB debugging or an emulator with Android 7.0 (API 24) or above. |
| Codex (optional) | Install [Codex CLI](https://developers.openai.com/codex/cli/). In your terminal, run `codex login` and check `codex login status`. |
| Claude (optional) | Install [Claude Code](https://code.claude.com/docs/en/setup) and check `claude --version`. This integration requires 2.1.248 or later. In your terminal, run [`claude auth login` and `claude auth status`](https://code.claude.com/docs/en/cli-reference). |

Install packages with the [Android Studio SDK Manager](https://developer.android.com/studio/intro/update#sdk-manager) or [sdkmanager](https://developer.android.com/tools/sdkmanager). Set `JAVA_HOME` to the JDK directory and `ANDROID_HOME` to the SDK directory. Add their tools to `PATH`. Review the licenses shown by the installer.

```sh
sdkmanager "platforms;android-36" "build-tools;35.0.0" "platform-tools"
python3 tg.py doctor
```

The first build downloads Gradle, Google and Maven Central dependencies and an Android 16 image for Robolectric. Use your user-level [Gradle networking configuration](https://docs.gradle.org/8.13/userguide/networking.html) for proxies. Keep credentials out of the repository. The template follows the [AGP 8.11 compatibility table](https://developer.android.com/build/releases/agp-8-11-0-release-notes).

## 2. Choose how to describe your project

- **Local designer.** Run `python3 tg.py designer` and open the local address in your browser. Keep the terminal open while you work. Stop the server with Ctrl+C.
- **Offline form.** Run `python3 tg.py studio`, open `studio.html`, select English and choose Questionnaire. Save the download in the repository root. The form keeps answers local. Use `--out another.html` to create another copy.
- **Terminal.** Run `python3 tg.py ask --type app --lang en`. Press Enter to accept each assumption. Replace `app` with `game` for games.
- **File.** Copy [game.json](../../examples/game.json) or [app.json](../../examples/app.json). A complete brief requires `type`, `lang`, `name`, `package` and `goal`. Add applicable [questionnaire keys](../../catalog/questions.json). All values are strings. Use your own lowercase package with at least two segments, such as `dev.studio.orbit`.
- **Sequence memory game.** Start with [memory.json](../../examples/memory.json). The combination `"type": "game"` and `"preset": "memory"` selects a game where you repeat a sequence of flashes even without an AI provider.
- **One instruction.** Use `--goal` in place of `--brief`. Explicit flags override file values. Missing fields default to `game`, `es`, a sample name and `dev.example.demo`. Use `--lang en` for an English plan. Choose another package before distribution.

## 3. Generate, implement and verify

| Command | Result |
| --- | --- |
| `python3 tg.py new --brief brief.json --out out/demo` | Creates a standalone project with Wrapper, source, tests, `AGENTS.md`, `brief.json` and `PLAN.md`. Works without the SDK. |
| `python3 tg.py run --brief brief.json --out out/base` | Checks prerequisites, generates a starter and runs tests, Lint and the sample APK build. |
| `python3 tg.py run --brief brief.json --out out/product --codex --bundle` | Asks Codex to implement the brief and write `DELIVERY.md`. Verifies the result and builds an AAB too. |
| `python3 tg.py run --brief brief.json --out out/claude --claude --bundle` | Asks Claude Code to implement the brief and write `DELIVERY.md`. The toolkit then verifies the project and builds the APK and AAB. |
| `python3 tg.py check out/product --bundle` | Repeats checks on the generated project without regenerating files or invoking AI. |

Use a fresh directory for each project. For automated implementation, choose either `--codex` or `--claude`. The flags are mutually exclusive. Either provider receives project context and may charge for usage or consume quota. Review the brief and instructions before running.

Codex uses `workspace-write`. The Claude Code integration restricts the agent to file tools with no shell access. The toolkit runs Gradle separately with your user permissions to test and build the project. Use only trusted briefs and projects.

If Gradle fails after implementation, the tool saves the first log in `build/tg-check.log`, requests a fix and retries verification once. If it still fails, the project remains available and the command exits with an error. Setup, authentication and missing report issues are reported directly. A successful build alone cannot prove that the product meets the brief.

**Another assistant or resuming work.** Open the generated directory and give an agent with file access this prompt.

> Read AGENTS.md and PLAN.md. Implement the goal in complete flows and replace unnecessary samples. Check each criterion, fix failures and record actual results, pending decisions and limitations in DELIVERY.md. Do not distribute or use production keys.

## 4. Test the delivery

Enter the generated directory. On Windows use `gradlew.bat` instead of `./gradlew`.

```sh
./gradlew testDebugUnitTest lintDebug assembleDebug bundleRelease
adb devices
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Install only on your test device. For multiple devices use `adb -s SERIAL install -r ...`. Launch from the home screen. Check reports under `app/build/reports/`. All starters produce an unsigned bundle at `app/build/outputs/bundle/release/app-release.aab`. Before release, review [app signing](https://developer.android.com/studio/publish/app-signing), ownership, privacy, track and permissions.

- **Reflex game.** Tap an empty cell, then the diamond. Verify one point is added. Pause, wait, resume and check the time. Start another round after the deadline and check the best score.
- **Memory.** Repeat the flashing buttons in order. Check that the sequence grows by one after each successful round. Pause and resume, then make a mistake and verify that the best score survives a restart.
- **App.** Add two tasks, undo one and close the app. Expect one remaining on return. Confirm the count cannot drop below zero.
- **All projects.** Check Spanish and English, rotation, small displays, enlarged fonts, airplane mode and TalkBack. Record device, OS version, failures and pending tests.

## 5. Quick troubleshooting

| Symptom | Next check |
| --- | --- |
| Missing SDK or JDK | Check `javac -version`, `JAVA_HOME`, `ANDROID_HOME` and Android Studio’s Gradle JDK. Robolectric for API 36 needs Java 21. |
| Dependency download fails | Check access to Gradle, Google Maven and Maven Central. Try `./gradlew testDebugUnitTest --stacktrace`. Use `--offline` only with a complete cache. |
| Destination exists | Use `check` to verify the existing project or select a fresh directory for `new` or `run`. |
| APK still uses the sample mechanic | Check whether you used `--codex` or `--claude`, review the plan and delivery report, then resume in the same folder. |
| Wrapper changed | Verify provenance and the [official checksum](https://gradle.org/release-checksums/). The verifier targets the generator’s 8.13 Wrapper. |
