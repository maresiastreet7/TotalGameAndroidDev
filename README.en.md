<p align="center"><img src="docs/images/banner.svg" width="100%" alt="TotalGame Android Dev · Kotlin · SDK 36 · ES + EN"></p>
<p align="center"><a href="README.md">Español</a> · <b>English</b>　 /　 <a href="https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest">Downloads</a> · <a href="docs/en/tutorials.md">Tutorials</a> · <a href="docs/en/guide.md">Setup</a> · <a href="docs/en/catalog.md">Catalog</a> · <a href="LICENSE">MIT</a></p>

# TotalGameAndroidDev

Create Android games and apps from your computer’s browser. Try the three starters, describe your idea and choose **Claude Code**, **Codex** or **No AI**. Download an Android Studio project and, with the SDK installed, build a debug APK and an unsigned AAB.

[**Download the interactive demo**](https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest/download/demo.html) and open the HTML file in your browser. Play and save a `brief.json` without installing any tools or signing in.

![Local designer with three starters, AI options and an Echo Tiles game](docs/images/designer-en.png)

## Launch the designer

Extract the [latest release ZIP](https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest) or clone the repository. With Python 3.10 or later, run the command below from the folder containing `tg.py`. Windows users can replace `python3` with `py -3`.

```sh
python3 tg.py designer
```

1. Open `http://127.0.0.1:8765/` on the same computer. Leave the terminal open. Press Ctrl+C to stop the server.
2. Choose a starter or import your JSON. Enter a name, Android package ID and goal. Customize the [questionnaire](docs/questionnaire.md) to cover controls, difficulty, privacy and acceptance criteria.
3. Pick a generation mode and output files. Click **Create project**. Open **My projects** to see logs, cancel a job and download results. Work is saved under `out/designer/`.
4. Test the APK on a device or emulator. The browser preview plays the initial starter. Verify AI changes in the generated project.

| Mode | What it does | What you need |
| --- | --- | --- |
| No AI | Customizes the starter name and package and records the idea in `PLAN.md`. | Python to export source. |
| Claude Code | Edits project files and writes `DELIVERY.md`. The generator runs Gradle separately. | [Claude Code](https://code.claude.com/docs/en/setup) 2.1.248 or later and `claude auth login`. |
| Codex | Implements your idea inside the project and writes `DELIVERY.md`. | [Codex CLI](https://developers.openai.com/codex/cli/) and `codex login`. |

The designer uses your existing terminal sessions. **Keep keys out of the form.** The selected provider receives project context and may charge for usage. Only use trusted briefs. [Security and privacy](SECURITY.md).

## Try a sample

| Starter | What you can do | Brief |
| --- | --- | --- |
| Lumen Relay | Tap as many lit diamonds as you can in 20 seconds. | [game.json](examples/game.json) |
| Echo Tiles | Memorize flashes and repeat an increasingly long sequence. | [memory.json](examples/memory.json) |
| Pocket Tally | Count tasks and undo mistakes while keeping your total across launches. | [app.json](examples/app.json) |

To build, install [JDK 21, SDK 36 and Build Tools 35.0.0](docs/en/guide.md). Gradle Wrapper is included. The first run downloads dependencies.

```sh
python3 tg.py doctor
python3 tg.py run --brief examples/memory.json --out out/echo --bundle
```

Find the APK under `out/echo/app/build/outputs/apk/debug/app-debug.apk`. To verify again, run `python3 tg.py check out/echo --bundle`. Generate projects in fresh directories to preserve previous work.

## Automate an idea with AI

```sh
python3 tg.py run --lang en --preset memory --name "Pulse" --package dev.example.pulse --goal "Add three speed levels to choose from before playing. Keep a separate high score for each level." --out out/pulse --claude --bundle
```

Replace `--claude` with `--codex` to switch agents. For source only, replace `run` with `new` and omit `--bundle`. With `run`, the generator runs tests, Lint and the build. If Gradle fails after the agent’s changes, it requests a fix and retries verification once. Review the changes and delivery report.

[**Tutorials**](docs/en/tutorials.md) · [Setup and troubleshooting](docs/en/guide.md) · [Choosing an engine](docs/en/research.md) · [Downloadable catalog](https://github.com/maresiastreet7/TotalGameAndroidDev/releases/latest/download/studio.html)

## 200 repositories in 20 categories

[Architecture](docs/en/catalog.md#s01) · [Engines](docs/en/catalog.md#s02) · [UI](docs/en/catalog.md#s03) · [Data](docs/en/catalog.md#s04) · [Networking](docs/en/catalog.md#s05) · [Graphics and physics](docs/en/catalog.md#s06) · [Audio and video](docs/en/catalog.md#s07) · [Tests](docs/en/catalog.md#s08) · [Gradle](docs/en/catalog.md#s09) · [Distribution](docs/en/catalog.md#s10)

[Performance](docs/en/catalog.md#s11) · [Multiplayer and billing](docs/en/catalog.md#s12) · [Art and levels](docs/en/catalog.md#s13) · [Kotlin](docs/en/catalog.md#s14) · [Identity](docs/en/catalog.md#s15) · [Devices](docs/en/catalog.md#s16) · [On-device AI](docs/en/catalog.md#s17) · [Tools](docs/en/catalog.md#s18) · [Agents](docs/en/catalog.md#s19) · [Published games](docs/en/catalog.md#s20)

Every entry explains a use case and a trade-off to consider. External projects retain their own licenses. The starter runs without installing all 200 projects. [Method and limits](docs/en/research.md) · [Contributing](CONTRIBUTING.md) · [Third-party notices](THIRD_PARTY.md)
