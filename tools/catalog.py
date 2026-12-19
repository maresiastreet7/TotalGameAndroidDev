"""Generate bilingual reference pages and audit upstream metadata / Generar y revisar el catálogo."""
import argparse
import datetime
import json
from pathlib import Path
import re
import sys
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "catalog/projects.json"


def entries(data):
    for section in data["sections"]:
        yield from section["repos"]


def validate(data):
    datetime.date.fromisoformat(data["checked"])
    seen = set()
    for item in entries(data):
        name = item["repo"]
        if not re.fullmatch(r"[a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+", name) or name.lower() in seen:
            raise ValueError(f"Duplicado o inválido / Duplicate or invalid → {name}")
        seen.add(name.lower())
        if datetime.date.fromisoformat(item["pushed"]) > datetime.date.fromisoformat(data["checked"]):
            raise ValueError(name)
        if not item["license"] or not isinstance(item["archived"], bool):
            raise ValueError(name)
        for lang in ("es", "en"):
            if len(item[lang]) != 2 or not all(text.strip() and "|" not in text and "\n" not in text for text in item[lang]):
                raise ValueError(f"{name} · {lang}")


def render(data, lang):
    es = lang == "es"
    sections = data["sections"]
    lines = ["# " + ("Catálogo de Android" if es else "Android catalog"), "",
             "[Inicio](../../README.md) · [English](../en/catalog.md) · [Metodología](research.md)" if es else
             "[Home](../../README.en.md) · [Español](../es/catalog.md) · [Method](research.md)", "",
             f"**{len(list(entries(data)))} " + ("repositorios" if es else "repositories") +
             f" · {len(sections)} " + ("categorías" if es else "categories") + f" · {data['checked']}**", "",
             ("La fecha indica el último envío de código o referencias que registró GitHub al consultar los datos. "
              "Comprueba la licencia de la versión y los recursos. ⚠ indica archivo o licencia por revisar. "
              "Los proyectos archivados sirven como referencia histórica." if es else
              "Dates show GitHub’s last recorded push at the time of review. Check the license for your selected "
              "version and its assets. ⚠ marks an archive or a license to review. Archived projects are historical references."), ""]
    for i, section in enumerate(sections, 1):
        lines.append(f"{i}. [{section[lang]}](#s{i:02}) · {len(section['repos'])}")
    for i, section in enumerate(sections, 1):
        lines.extend(["", f'<a name="s{i:02}"></a>', "", f"## {i:02} · {section[lang]}", "",
                      "| Repositorio | Aplicación práctica | Antes de elegir | Licencia · Último envío |" if es else
                      "| Repository | Practical use | Before choosing | License · Last push |",
                      "| --- | --- | --- | --- |"])
        for item in section["repos"]:
            repo = item["repo"]
            status = ("<br>⚠ Archivado" if es else "<br>⚠ Archived") if item["archived"] else ""
            license_id = item["license"]
            if license_id == "NOASSERTION":
                license_id = "⚠ Revisar" if es else "⚠ Review"
            use, caveat = item[lang]
            lines.append(f"| [{repo}](https://github.com/{repo}){status} | {use} | {caveat} | {license_id}<br>{item['pushed']} |")
    return "\n".join(lines) + "\n"


def audit(data):
    # Read-only. Any upstream changes need editorial review before merging.
    # Solo lectura. Los cambios externos requieren revisión antes de incorporarlos.
    changes = 0
    for item in entries(data):
        name = item["repo"]
        req = urllib.request.Request(f"https://api.github.com/repos/{name}",
                                     headers={"User-Agent": "TotalGameAndroidDev-catalog"})
        try:
            with urllib.request.urlopen(req, timeout=25) as response:
                info = json.load(response)
        except OSError as exc:
            print(name, exc, file=sys.stderr)
            return 1
        upstream = {"repo": info["full_name"], "archived": info["archived"],
                    "license": (info["license"] or {}).get("spdx_id") or "NOASSERTION"}
        if any(item[k] != v for k, v in upstream.items()) or info["disabled"] or info["private"]:
            changes += 1
            print(name, upstream)
        time.sleep(1)
    return int(changes > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verificar archivos / Check generated files")
    parser.add_argument("--audit", action="store_true", help="Consultar GitHub / Query GitHub")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    validate(data)
    for lang in ("es", "en"):
        path = ROOT / f"docs/{lang}/catalog.md"
        text = render(data, lang)
        if args.check or args.audit:
            if path.read_text(encoding="utf-8") != text:
                print(f"{path} → python3 tools/catalog.py", file=sys.stderr)
                return 1
        else:
            path.write_text(text, encoding="utf-8")
    print(f"OK · {len(list(entries(data)))} · {data['checked']}")
    return audit(data) if args.audit else 0


if __name__ == "__main__":
    sys.exit(main())
