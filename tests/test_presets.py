import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import tg


class PresetTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dest = Path(temp.name)

    def test_examples_include_license_and_only_selected_model(self):
        models = {"game": "Round", "app": "Tally", "memory": "Memory"}
        for preset, model in models.items():
            with self.subTest(preset=preset):
                brief = tg.load(tg.ROOT / f"examples/{preset}.json")
                project = self.dest / preset
                tg.generate(project, brief)
                self.assertEqual((project / "LICENSE").read_bytes(), (tg.ROOT / "LICENSE").read_bytes())
                package = brief["package"].replace(".", "/")
                src = project / "app/src"
                for variant, suffix in (("main", ".kt"), ("test", "Test.kt")):
                    expected = src / variant / "java" / package / (model + suffix)
                    candidates = {name + suffix for name in models.values()}
                    self.assertEqual({p for p in src.rglob("*.kt") if p.name in candidates}, {expected})
                    self.assertIn("package " + brief["package"], expected.read_text(encoding="utf-8"))

    def test_memory_labels(self):
        brief = tg.load(tg.ROOT / "examples/memory.json")
        project = self.dest / "memory"
        tg.generate(project, brief)
        self.assertEqual(tg.load(project / "brief.json")["preset"], "memory")
        labels = []
        for folder, watch, turn in (("values", "Watch", "Your turn"), ("values-es", "Observa", "Tu turno")):
            root = ET.parse(project / f"app/src/main/res/{folder}/strings.xml")
            strings = {item.attrib["name"]: item.text for item in root.iter("string")}
            self.assertEqual(strings["app_name"], brief["name"])
            self.assertIn(watch, strings["watch"])
            self.assertIn(turn, strings["copy_tiles"])
            labels.append(strings.keys())
        self.assertEqual(*labels)

    def test_preset_must_match_type(self):
        project = self.dest / "invalid"
        for kind, invalid in (("app", ("memory", "game")), ("game", ("app", "unknown"))):
            brief = tg.load(tg.ROOT / f"examples/{kind}.json")
            tg.validate(dict(brief, preset=kind))
            for preset in invalid:
                with self.subTest(kind=kind, preset=preset):
                    with self.assertRaises(ValueError):
                        tg.generate(project, dict(brief, preset=preset))
                    self.assertFalse(project.exists())
