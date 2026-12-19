<p align="center"><img src="docs/images/banner.svg" width="100%" alt="TotalGame Android Dev • Kotlin • SDK 36 • ES + EN"></p>

<p align="center"><a href="README.md">Español</a> · <b>English</b>　 /　 <a href="docs/en/catalog.md">Catalog</a> · <a href="docs/en/guide.md">Guide</a> · <a href="docs/en/research.md">Research</a> · <a href="docs/questionnaire.md">Questionnaire</a></p>

# TotalGameAndroidDev

Turn an idea into a project you can open in Android Studio. Pick a game or an app, describe what should happen and check the result with tests, Lint and an APK. Enable the Codex CLI integration to have an agent implement your idea.

**200 public repositories** · **20 categories** · **2 Kotlin starters** · **English and Spanish**

## Start here

| You want to… | First step |
| --- | --- |
| Browse engines, libraries and tools | Open the [annotated catalog](docs/en/catalog.md) or search with `python3 tg.py search "physics" --lang en`. |
| Prepare a brief without Android Studio | Run `python3 tg.py studio` and open the local file `studio.html`. Filter repositories and download your `brief.json`. |
| Try a game on Android | Build **Lumen Relay**. Tap as many lit diamonds as you can in 20 seconds. |
| Create a simple app | Build **Pocket Tally**. Count tasks, undo mistakes and keep the total offline. |
| Choose between Kotlin, Godot, libGDX and C++ | Review the [development paths](docs/en/research.md). |

## From idea to APK

Python 3.10 or later runs the catalog, questionnaire and generator. Building requires [JDK 21 and Android SDK 36](docs/en/guide.md). The Gradle Wrapper is included.

```sh
git clone https://github.com/maresiastreet7/TotalGameAndroidDev.git
cd TotalGameAndroidDev
python3 tg.py doctor
python3 tg.py run --brief examples/game.json --out out/lumen
python3 tg.py run --brief examples/app.json --out out/tally
```

Find the game's APK at `out/lumen/app/build/outputs/apk/debug/app-debug.apk`. Add `--bundle` at creation time for an unsigned AAB. Choose a new directory for each project. Repeat checks with `python3 tg.py check out/lumen`.

## Give the AI a task

With [Codex CLI](https://developers.openai.com/codex/cli/) installed and signed in, you can start from one instruction.

```sh
python3 tg.py run --lang en --type game --name "Pulse" --package dev.example.pulse --goal "Build a four-light memory game. Extend the sequence after each success, save the best score and allow replay after a loss." --out out/pulse --codex
```

Use the [questionnaire](docs/questionnaire.md) first to specify controls, audience, privacy, difficulty or acceptance tests.

```sh
python3 tg.py ask --type game --lang en --out brief.json
python3 tg.py run --brief brief.json --out out/my-game --codex --bundle
```

The agent receives a plan with assumptions clearly marked. After implementation, the command runs the checks and allows one repair attempt if Gradle fails. Read `DELIVERY.md` and test on your device. **Omitting `--codex` builds the sample starter** with your name, package and plan. You can also use [another assistant](docs/en/guide.md).

## Browse by task

[Architecture](docs/en/catalog.md#s01) · [Engines](docs/en/catalog.md#s02) · [UI](docs/en/catalog.md#s03) · [Data](docs/en/catalog.md#s04) · [Networking](docs/en/catalog.md#s05) · [Graphics and physics](docs/en/catalog.md#s06) · [Audio and video](docs/en/catalog.md#s07) · [Tests](docs/en/catalog.md#s08) · [Gradle](docs/en/catalog.md#s09) · [Distribution](docs/en/catalog.md#s10)

[Performance](docs/en/catalog.md#s11) · [Multiplayer and billing](docs/en/catalog.md#s12) · [Art and levels](docs/en/catalog.md#s13) · [Kotlin](docs/en/catalog.md#s14) · [Identity](docs/en/catalog.md#s15) · [Devices](docs/en/catalog.md#s16) · [On-device AI](docs/en/catalog.md#s17) · [Tools](docs/en/catalog.md#s18) · [Agents](docs/en/catalog.md#s19) · [Published games](docs/en/catalog.md#s20)

Every entry explains a use case and a trade-off to consider. External projects retain their own licenses. The starter runs without installing all 200 projects. [Method and limits](docs/en/research.md) · [Contributing](CONTRIBUTING.md) · [Third-party notices](THIRD_PARTY.md)
