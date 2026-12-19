import copy
import io
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import tg
from tools import catalog


class ToolkitTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dest = Path(temp.name) / "output"
        self.game = tg.load(tg.ROOT / "examples/game.json")
        self.app = tg.load(tg.ROOT / "examples/app.json")

    def test_examples_are_distinct_and_localized(self):
        for brief, model, unwanted in [(self.game, "Round", "Tally"), (self.app, "Tally", "Round")]:
            project = self.dest / model
            tg.generate(project, brief)
            tg.verify_wrapper(project)
            base = project / "app/src/main"
            sources = base / "java" / brief["package"].replace(".", "/")
            self.assertTrue((sources / f"{model}.kt").is_file())
            self.assertFalse((sources / f"{unwanted}.kt").exists())
            self.assertIn(brief["goal"], (project / "PLAN.md").read_text(encoding="utf-8"))
            self.assertEqual(tg.load(project / "brief.json"), brief)
            self.assertIn(brief["package"], (project / "app/build.gradle.kts").read_text())
            self.assertFalse((project / "local.properties").exists())
            self.assertFalse((project / "app/build").exists())
            self.assertEqual(ET.parse(base / "AndroidManifest.xml").findall("uses-permission"), [])
            keys = []
            for lang in ("values", "values-es"):
                root = ET.parse(base / f"res/{lang}/strings.xml")
                keys.append({item.attrib["name"] for item in root.iter("string")})
            self.assertEqual(*keys)
            for path in project.rglob("*.kt"):
                self.assertIn("package " + brief["package"], path.read_text(encoding="utf-8"))

    def test_name_escaping_and_unicode(self):
        tg.generate(self.dest, dict(self.game, name="Ámbar & Luna's"))
        root = ET.parse(self.dest / "app/src/main/res/values/strings.xml")
        self.assertEqual(root.find("string").text, "Ámbar & Luna\\'s")

    def test_invalid_inputs_never_create_destination(self):
        for key, value in [("goal", ""), ("type", "other"), ("package", "../foo"), ("package", "a.class"),
                           ("package", "a.bad-id"), ("lang", "de"), ("name", "@bad"), ("goal", 1),
                           ("flow", "for apps only"), ("unknown", "field")]:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                tg.generate(self.dest, dict(self.game, **{key: value}))
            self.assertFalse(self.dest.exists())

    def test_existing_destination_is_untouched(self):
        self.dest.mkdir()
        (self.dest / "keep").touch()
        with self.assertRaises(ValueError):
            tg.generate(self.dest, self.game)
        self.assertEqual(list(self.dest.iterdir()), [self.dest / "keep"])

    def test_rollback_on_copy_error(self):
        with patch.object(tg, "copy_project", side_effect=OSError), self.assertRaises(OSError):
            tg.generate(self.dest, self.game)
        self.assertFalse(self.dest.exists())

    def test_wrapper_integrity(self):
        tg.generate(self.dest, self.app)
        (self.dest / "gradle/wrapper/gradle-wrapper.jar").write_bytes(b"unexpected")
        with self.assertRaises(ValueError):
            tg.check(self.dest)

    def test_conditional_questions_and_defaults(self):
        for brief in (self.game, self.app):
            for lang in ("es", "en"):
                plan = tg.plan(dict(brief, lang=lang))
                self.assertIn("Supuesto" if lang == "es" else "Assumption", plan)
                for q in tg.load(tg.ROOT / "catalog/questions.json"):
                    self.assertEqual(q[lang][0] in plan, q.get("type", brief["type"]) == brief["type"])

    def test_interactive_brief(self):
        with patch("builtins.input", side_effect=["Orbit", "dev.demo.orbit", "Un juego"] + [""] * 20), \
                patch("sys.stdout", new=io.StringIO()), \
                patch.object(sys, "argv", ["tg.py", "ask", "--out", str(self.dest)]):
            self.assertEqual(tg.main(), 0)
        self.assertEqual(tg.load(self.dest)["goal"], "Un juego")

    def test_catalog_integrity(self):
        data = tg.load(catalog.DATA)
        catalog.validate(data)
        self.assertGreaterEqual(len(list(catalog.entries(data))), 200)
        for lang in ("es", "en"):
            self.assertEqual(catalog.render(data, lang), (tg.ROOT / f"docs/{lang}/catalog.md").read_text(encoding="utf-8"))
        data["sections"].append(copy.deepcopy(data["sections"][0]))
        with self.assertRaises(ValueError):
            catalog.validate(data)

    def test_studio(self):
        tg.studio(self.dest)
        html = self.dest.read_text(encoding="utf-8")
        self.assertNotIn("{{projects}}", html)
        self.assertIn("godotengine/godot", html)
        ids = re.findall(r' id="([^"]+)"', html)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertNotIn("<script src=", html)

    def test_agent_contract_without_network(self):
        self.dest.mkdir()
        with patch.object(subprocess, "run") as run:
            with self.assertRaises(ValueError):
                tg.implement(self.dest, "es")
            (self.dest / "DELIVERY.md").write_text("ok")
            tg.implement(self.dest, "en")
            self.assertEqual(run.call_args.args[0][:4], ["codex", "exec", "--sandbox", "workspace-write"])
            self.assertEqual(run.call_args.kwargs["cwd"], self.dest)
            self.assertTrue(run.call_args.kwargs["check"])

    def test_agent_has_one_repair_attempt(self):
        calls = []

        def simulate(command, **kwargs):
            calls.append(command)
            if command[0] == "codex":
                (self.dest / "DELIVERY.md").write_text("Report")
                return subprocess.CompletedProcess(command, 0)
            if len(calls) == 2:
                return subprocess.CompletedProcess(command, 1, stdout="Gradle failure")
            raise subprocess.CalledProcessError(1, command)

        args = ["tg.py", "run", "--goal", "Sample", "--codex", "--out", str(self.dest)]
        with patch.object(tg, "doctor", return_value=True), patch.object(tg.shutil, "which", return_value="codex"), \
                patch.object(subprocess, "run", side_effect=simulate), patch.object(sys, "argv", args), \
                self.assertRaises(subprocess.CalledProcessError):
            tg.main()
        self.assertEqual(len(calls), 4)
        self.assertIn("tg-check.log", calls[2][-1])
        self.assertEqual((self.dest / "build/tg-check.log").read_text(), "Gradle failure")

    def test_run_without_explicit_agent_only_builds(self):
        args = ["tg.py", "run", "--goal", "Sample", "--out", str(self.dest)]
        with patch.object(tg, "doctor", return_value=True), patch.object(tg, "check") as check, \
                patch.object(tg, "implement") as agent, patch.object(sys, "argv", args):
            self.assertEqual(tg.main(), 0)
            check.assert_called_once_with(self.dest, False)
            agent.assert_not_called()

    def test_failure_propagates(self):
        tg.generate(self.dest, self.app)
        with patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gradle")), \
                self.assertRaises(subprocess.CalledProcessError):
            tg.check(self.dest)

    def test_local_markdown_links(self):
        for parent in (tg.ROOT, tg.ROOT / "docs/en", tg.ROOT / "docs/es"):
            for path in parent.glob("*.md"):
                for link in re.findall(r'\]\(([^ )]+)\)', path.read_text(encoding="utf-8")):
                    if link.startswith(("https://", "#")):
                        continue
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), f"{path} → {link}")


if __name__ == "__main__":
    unittest.main()
