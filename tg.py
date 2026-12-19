#!/usr/bin/env python3
"""TotalGameAndroidDev · Android project generator / Generador de proyectos Android."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unicodedata
from xml.sax.saxutils import escape

from tools.providers import agent_command

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "templates/android"
WRAPPER_SHA = "81a82aaea5abcc8ff68b3dfcb58b3c3c429378efd98e7433460610fecd7ae45f"
RESERVED = set("""abstract actual as assert boolean break byte case catch char class const
continue default do double else enum extends false final finally float for fun goto if
implements import in instanceof int interface is long native new null object package private
protected public return short static strictfp super switch synchronized this throw throws
transient true try typealias typeof val var void volatile when while""".split())


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def questions(kind):
    return [q for q in load(ROOT / "catalog/questions.json") if q.get("type", kind) == kind]


def validate(data):
    if not isinstance(data, dict):
        raise ValueError("Se necesita un objeto JSON / Expected a JSON object")
    for key in ("lang", "type", "package", "name", "goal"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"{key} — Campo obligatorio / Required field")
    if data["lang"] not in ("es", "en") or data["type"] not in ("game", "app"):
        raise ValueError("lang = es | en, type = game | app")
    presets = ("game", "memory") if data["type"] == "game" else ("app",)
    if data.get("preset", data["type"]) not in presets:
        raise ValueError("Plantilla incompatible / Incompatible preset")
    allowed = {"lang", "type", "name", "package", "preset"} | {q["key"] for q in questions(data["type"])}
    for key, value in data.items():
        if key not in allowed or not isinstance(value, str) or len(value) > 4000:
            raise ValueError(f"{key} — Campo o texto no válido / Invalid field or text")
    package = data["package"]
    if (len(package) > 150 or not re.fullmatch(r"[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+", package)
            or RESERVED.intersection(package.split("."))):
        raise ValueError("Identificador no válido / Invalid package, e.g. dev.example.lumen")
    name = data["name"]
    if not re.fullmatch(r"[^\W_][\w .&'’+()!-]{0,59}", name) or name != name.strip():
        raise ValueError("Nombre no válido / Invalid name, e.g. Lumen Relay (1–60)")
    return data


def write_new(path, contents):
    with path.open("x", encoding="utf-8") as file:
        file.write(contents)
    print(path)


def ask(args):
    es = args.lang == "es"
    data = {"lang": args.lang, "type": args.type}
    data["name"] = input("Nombre / Name > ").strip()
    data["package"] = input("ID (dev.example.demo) > ").strip() or "dev.example.demo"
    for q in questions(args.type):
        label, default = q[args.lang]
        print(label)
        if default:
            print(f"[{default}]")
        answer = input("> ").strip()
        if answer:
            data[q["key"]] = answer
        elif not default:
            raise ValueError("Falta el objetivo" if es else "Missing goal")
    write_new(args.out, dump(validate(data)))


def plan(data):
    lang = data["lang"]
    items = [f"# {data['name']} · {data['package']}", ""]
    for q in questions(data["type"]):
        label, default = q[lang]
        answer = data.get(q["key"], "").strip()
        if data.get("preset") == "memory":
            if q["key"] == "loop":
                default = ("Repite una secuencia cada vez más larga. Un error acaba la ronda."
                           if lang == "es" else "Repeat a growing sequence. One mistake ends the round.")
            elif q["key"] == "progress":
                default = ("Añade una casilla por ronda y guarda el récord local."
                           if lang == "es" else "Add one tile per round and keep a local best.")
        mark = "" if answer else (" · Supuesto" if lang == "es" else " · Assumption")
        items.extend([f"## {label}{mark}", "", answer or default, ""])
    return "\n".join(items)


def verify_wrapper(project):
    jar = project / "gradle/wrapper/gradle-wrapper.jar"
    if hashlib.sha256(jar.read_bytes()).hexdigest() != WRAPPER_SHA:
        raise ValueError("Gradle Wrapper inesperado / Unexpected Gradle Wrapper")


def copy_project(project, data):
    package = data["package"]
    preset = data.get("preset", data["type"])
    verify_wrapper(BASE)
    for name in ("LICENSE", "CLAUDE.md"):
        shutil.copy2(ROOT / name, project / name)
    for name in (".gitignore", "gradlew", "gradlew.bat", "gradle.properties",
                 "settings.gradle.kts", "build.gradle.kts"):
        shutil.copy2(BASE / name, project / name)
    shutil.copytree(BASE / "gradle", project / "gradle")
    (project / "gradlew").chmod(0o755)
    sources = {"app/build.gradle.kts": BASE / "app/build.gradle.kts"}
    for path in (BASE / "app/src").rglob("*"):
        if path.is_file() and not (preset != "game" and path.name in ("Round.kt", "RoundTest.kt")):
            sources[path.relative_to(BASE).as_posix()] = path
    if preset != "game":
        overlay = ROOT / "templates" / preset
        for path in overlay.rglob("*"):
            if path.is_file():
                sources["app/src/" + path.relative_to(overlay).as_posix()] = path
    for name, path in sources.items():
        dest = project / name.replace("dev/totalgame/starter", package.replace(".", "/"))
        dest.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix not in (".kt", ".kts", ".xml"):
            shutil.copy2(path, dest)
            continue
        text = path.read_text(encoding="utf-8").replace("dev.totalgame.starter", package)
        if path.name == "strings.xml":
            text = text.replace("Lumen Relay", escape(data["name"]).replace("'", "\\'"))
        dest.write_text(text, encoding="utf-8")
    (project / "brief.json").write_text(dump(data), encoding="utf-8")
    (project / "PLAN.md").write_text(plan(data), encoding="utf-8")
    for name in ("AGENTS.md", "README.md"):
        shutil.copy2(ROOT / "templates" / name, project / name)


def generate(project, data):
    validate(data)
    if project.exists() or project.is_symlink():
        raise ValueError(f"{project} — El destino ya existe / Destination already exists")
    project.mkdir(parents=True)
    try:
        copy_project(project, data)
    except Exception:
        shutil.rmtree(project)
        raise
    print(f"Proyecto / Project → {project.resolve()}", flush=True)


def requirements():
    sdk = os.getenv("ANDROID_HOME") or os.getenv("ANDROID_SDK_ROOT")
    java = os.getenv("JAVA_HOME")
    javac = Path(java) / "bin/javac" if java else shutil.which("javac")
    if java and os.name == "nt":
        javac = javac.with_suffix(".exe")
    version = ""
    if javac and Path(javac).is_file():
        result = subprocess.run([str(javac), "-version"], capture_output=True, text=True)
        version = result.stdout + result.stderr
    checks = {
        "JDK 21 (JAVA_HOME)": bool(re.search(r"javac 21\b", version)),
        "ANDROID_HOME · platforms;android-36": bool(sdk and (Path(sdk) / "platforms/android-36/android.jar").is_file()),
        "ANDROID_HOME · build-tools;35.0.0": bool(sdk and (Path(sdk) / "build-tools/35.0.0/source.properties").is_file()),
    }
    return checks


def doctor():
    checks = requirements()
    for item, ok in checks.items():
        print("[OK]" if ok else "[FALTA / MISSING]", item)
    print("Codex CLI (opcional / optional)", shutil.which("codex") or "—")
    print("Claude Code (opcional / optional)", shutil.which("claude") or "—")
    return all(checks.values())


def check(project, bundle=False, *, capture=False):
    verify_wrapper(project)
    print("Gradle / Android", flush=True)
    tasks = ["testDebugUnitTest", "lintDebug", "assembleDebug"]
    if bundle:
        tasks.append("bundleRelease")
    wrapper = "gradlew.bat" if os.name == "nt" else "gradlew"
    command = [str(project.resolve() / wrapper), *tasks]
    if capture:
        result = subprocess.run(command, cwd=project, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, errors="replace")
        print(result.stdout)
        if result.returncode:
            log = project / "build/tg-check.log"
            log.parent.mkdir(exist_ok=True)
            log.write_text(result.stdout, encoding="utf-8")
            result.check_returncode()
    else:
        subprocess.run(command, check=True, cwd=project)
    files = ["apk/debug/app-debug.apk"]
    if bundle:
        files.append("bundle/release/app-release.aab")
    for name in files:
        path = project / "app/build/outputs" / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Falta el artefacto / Missing artifact → {path}")
        print(f"{path} · SHA-256 {hashlib.sha256(path.read_bytes()).hexdigest()}")


def implement(project, lang, *, provider="codex", repair=False):
    prompt = (
        "Lee AGENTS.md y PLAN.md. Implementa el objetivo completo dentro de este proyecto. "
        "Verifica los criterios de aceptación y registra pruebas, supuestos y pendientes en DELIVERY.md."
        if lang == "es" else
        "Read AGENTS.md and PLAN.md. Implement the entire goal inside this project. "
        "Check acceptance criteria and record tests, assumptions and pending work in DELIVERY.md."
    )
    if repair:
        prompt += (" Corrige el fallo de Gradle registrado en build/tg-check.log sin eliminar pruebas."
                   if lang == "es" else
                   " Fix the Gradle failure in build/tg-check.log without deleting tests.")
    if provider == "claude":
        prompt += (" Utiliza solo herramientas de archivos. La verificación con Gradle es externa. "
                   "Indica las verificaciones pendientes. Mantén intactos los scripts de compilación."
                   if lang == "es" else
                   " Use file tools only. Gradle verification is external. "
                   "Record pending checks. Keep build scripts intact.")
    print(f"IA / AI → {provider}", flush=True)
    subprocess.run(agent_command(provider, prompt),
                   cwd=project, check=True, stdin=subprocess.DEVNULL)
    report = project / "DELIVERY.md"
    if not report.is_file() or not report.read_text(encoding="utf-8").strip():
        raise ValueError("Falta el informe de la IA / Missing AI report (DELIVERY.md)")


def create(args):
    data = load(args.brief) if args.brief else {}
    if not isinstance(data, dict):
        raise ValueError("JSON no válido / Invalid JSON")
    for key in ("type", "lang", "goal", "name", "package", "preset"):
        if getattr(args, key) is not None:
            data[key] = getattr(args, key)
    data.setdefault("type", "app" if data.get("preset") == "app" else "game")
    data.setdefault("lang", "es")
    names = {"game": "Lumen Relay", "memory": "Echo Tiles", "app": "Pocket Tally"}
    data.setdefault("name", names.get(str(data.get("preset", data["type"])), "Demo"))
    data.setdefault("package", "dev.example.demo")
    validate(data)
    if args.command == "run" and not doctor():
        raise ValueError("Revisa el entorno / Check environment")
    if args.provider and not shutil.which(args.provider):
        raise ValueError(f"Instala el agente / Install agent → {args.provider}")
    generate(args.out, data)
    if args.provider:
        implement(args.out, data["lang"], provider=args.provider)
    if args.command == "new":
        return
    if not args.provider:
        print("Solo plantilla, sin IA / Starter only, AI disabled", flush=True)
        check(args.out, args.bundle)
        return
    try:
        check(args.out, args.bundle, capture=True)
    except subprocess.CalledProcessError:
        print("Reintento de Gradle con IA / Retrying Gradle with AI", flush=True)
        implement(args.out, data["lang"], provider=args.provider, repair=True)
        check(args.out, args.bundle)


def normalize(text):
    return "".join(c for c in unicodedata.normalize("NFD", text.casefold()) if not unicodedata.combining(c))


def search(args):
    for section in load(ROOT / "catalog/projects.json")["sections"]:
        for item in section["repos"]:
            if args.active and item["archived"]:
                continue
            if normalize(args.query) in normalize(" ".join([section[args.lang], item["repo"], item["license"], *item[args.lang]])):
                status = " · ARCHIVO / ARCHIVED" if item["archived"] else ""
                print(f"https://github.com/{item['repo']} · {item['license']}{status}", *item[args.lang], sep="\n  ")


def catalog_page():
    html = (ROOT / "tools/studio.html").read_text(encoding="utf-8")
    html = html.replace("{{banner}}", (ROOT / "docs/images/banner.svg").read_text(encoding="utf-8"))
    for key in ("projects", "questions"):
        value = json.dumps(load(ROOT / f"catalog/{key}.json"), ensure_ascii=False)
        html = html.replace("{{" + key + "}}", value.replace("<", "\\u003c"))
    return html


def studio(path):
    write_new(path, catalog_page())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor", help="Diagnóstico / Check prerequisites")
    editor = commands.add_parser("studio", help="Catálogo y formulario local / Offline catalog and form")
    editor.add_argument("--out", type=Path, default=Path("studio.html"))
    gui = commands.add_parser("designer", help="Estudio de creación local / Local game designer")
    gui.add_argument("--port", type=int, default=8765)
    gui.add_argument("--out", type=Path, default=ROOT / "out/designer")
    demo = commands.add_parser("demo", help="Demo interactiva sin conexión / Interactive offline demo")
    demo.add_argument("--out", type=Path, default=Path("demo.html"))
    find = commands.add_parser("search", help="Buscar repositorios / Search repositories")
    find.add_argument("query")
    find.add_argument("--lang", choices=["es", "en"], default="es")
    find.add_argument("--active", action="store_true", help="Omitir archivados / Skip archived")
    form = commands.add_parser("ask", help="Cuestionario / Questionnaire")
    form.add_argument("--lang", choices=["es", "en"], default="es")
    form.add_argument("--type", choices=["app", "game"], default="game")
    form.add_argument("--out", type=Path, default=Path("brief.json"))
    for name, help_text in (("new", "Generar / Scaffold"), ("run", "Generar y verificar / Scaffold and verify")):
        sub = commands.add_parser(name, help=help_text)
        sub.add_argument("--brief", type=Path)
        sub.add_argument("--goal", help="Objetivo / Goal")
        sub.add_argument("--type", choices=["app", "game"])
        sub.add_argument("--lang", choices=["es", "en"])
        sub.add_argument("--package")
        sub.add_argument("--preset", choices=["game", "memory", "app"])
        sub.add_argument("--name")
        sub.add_argument("--out", type=Path, required=True)
        agents = sub.add_mutually_exclusive_group()
        for provider, label in (("codex", "Codex CLI"), ("claude", "Claude Code")):
            agents.add_argument("--" + provider, dest="provider", action="store_const", const=provider,
                                help=f"Implementar con {label} / Implement with {label}")
        if name == "run":
            sub.add_argument("--bundle", action="store_true", help="Generar AAB sin firma / Build unsigned AAB")
    verify = commands.add_parser("check", help="Verificar proyecto / Verify project")
    verify.add_argument("project", type=Path)
    verify.add_argument("--bundle", action="store_true", help="Generar AAB sin firma / Build unsigned AAB")
    args = parser.parse_args()
    if args.command == "doctor":
        return 0 if doctor() else 1
    if args.command == "designer":
        from tools.designer_server import serve
        serve(args.out, args.port)
    elif args.command == "demo":
        from tools.designer_server import page
        write_new(args.out, page())
    elif args.command == "ask":
        ask(args)
    elif args.command == "studio":
        studio(args.out)
    elif args.command == "search":
        search(args)
    elif args.command == "check":
        check(args.project, args.bundle)
    else:
        create(args)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError, EOFError) as error:
        print(f"Error · {error}", file=sys.stderr)
        sys.exit(1)
