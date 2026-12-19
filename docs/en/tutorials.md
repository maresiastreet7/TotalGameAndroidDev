# Build and change your first Android game

[Español](../es/tutorials.md) · [Setup guide](guide.md) · [Home](../../README.en.md)

Run commands from the repository root. On Windows, replace `python3` with `py -3`. Give each new project a fresh folder. Use `check` to rebuild after editing.

## 1. Try a game or an app

With Python 3.10+ you can open the local designer in your browser. Follow the local URL printed by the command. Keep the terminal open while you work.

```sh
python3 tg.py designer
```

Select **Echo Tiles** and click **Play** in the demo. Watch which number lights up and repeat it when “Your turn” appears. Select **No AI** and **Source ZIP**. Click **Create project** and download `source.zip` from the results panel. Extract it and open the project in Android Studio. **My projects** contains your local history.

To change the game with AI, choose an installed provider. Try describing a game in one sentence. Add a rule you can test, such as “A wrong tap ends the round.” Stop the server with Ctrl+C when finished.

For Android builds, follow the [setup guide](guide.md) and run `python3 tg.py doctor`. Check for JDK 21, Android SDK Platform 36 and Build Tools 35.0.0. The first build needs internet access to download dependencies.

Pick one example and run its command. Each runs tests and Lint and builds a debug APK and an unsigned release bundle.

```sh
python3 tg.py run --brief examples/memory.json --out out/echo --bundle
python3 tg.py run --brief examples/game.json --out out/lumen --bundle
python3 tg.py run --brief examples/app.json --out out/tally --bundle
```

### Play on a phone or emulator

In Android Studio, choose **File → Open** and select the generated folder containing `settings.gradle.kts`, such as `out/echo`. Set the Gradle JDK to 21 and wait for sync. Start an API 24+ emulator in **Device Manager**, or enable USB debugging on an Android 7+ phone, connect it and authorize the computer. Select the device and the **app** configuration, then press **Run ▶**.

| Project | Try this |
| --- | --- |
| Echo Tiles | Watch the four numbered tiles in the 2×2 grid. Repeat the flashes in order. Check that the next sequence grows, then deliberately miss and try again. |
| Lumen Relay | Tap the lit diamond and then an empty cell. Only the first tap should score. Pause, wait and resume to check the clock. |
| Pocket Tally | Add one offline, reopen the app and check the saved total. Undo repeatedly and check that the count stays at or above zero. |

To test the built APK directly, run `adb devices` with one authorized device connected, then `adb install -r out/echo/app/build/outputs/apk/debug/app-debug.apk`. Open Echo Tiles from the launcher. The unsigned `app/build/outputs/bundle/release/app-release.aab` still needs signing before distribution.

## 2. Make Lumen Relay a ten-second challenge

Generate Lumen Relay above. In Android Studio open `out/lumen` and use **Navigate → File** to find each file under `app/src`.

1. In `Round.kt` add `const val ROUND_MS = 10_000L` after the imports, outside the class. Set the constructor default to `var left: Long = ROUND_MS,` and the reset in `toggle` to `left = ROUND_MS`.
2. In `MainActivity.kt` use `state?.getLong("left") ?: ROUND_MS,` so a saved time takes precedence.
3. In `main/res/values/strings.xml` change the `ready` message to say “10 seconds”. In `main/res/values-es/strings.xml` use “10 segundos”.
4. In `RoundTest.kt`, update the two remaining-time expectations in `pauseFreezesTimeAndInput` to `9_000L` and `8_000L`. Keep the simulated pause timestamps. In `deadlineExcludesHitAndReplayKeepsRecord` use `9_999` and `10_000` for the two hits, `11_000` for replay and `10_000L` for the final time assertion. Only the hit just before the deadline counts.

```sh
python3 tg.py check out/lumen --bundle
```

Run the app again. Finish one round with a point. Replay should start at ten seconds with zero points and retain the record.

## 3. Create an original game with an agent

Copy [game.json](../../examples/game.json) to `orbit.json` in the repository root. Set `lang` to `en`, `name` to `Orbit Courier` and `package` to `dev.example.orbitcourier`. Replace `goal` with “Tap to switch between two orbits and collect parcels.” Set `acceptance` to “Each parcel scores once. A collision ends play. Restart clears the score.”

From your terminal, use one installed, authenticated CLI. The provider may receive project files and charge for usage. For Claude Code, run

```sh
python3 tg.py run --brief orbit.json --out out/orbit --claude --bundle
```

For Codex CLI, substitute `--codex` for `--claude`. Review the generated changes and `DELIVERY.md`. Open `out/orbit` in Android Studio and test all three rules. After fixes, run `python3 tg.py check out/orbit --bundle`.
