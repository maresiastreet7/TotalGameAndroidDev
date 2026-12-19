from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

import tg
from tools.export import export_project


class ExportTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / "project"
        self.archive = self.root / "source.zip"
        tg.generate(self.project, tg.load(tg.ROOT / "examples/app.json"))

    def test_project_contents(self):
        (self.project / "DELIVERY.md").write_text("Entrega", encoding="utf-8")
        (self.project / "gradlew").chmod(0o644)
        expected = {p.relative_to(self.project).as_posix() for p in self.project.rglob("*")
                    if p.is_file()}
        for name in (
            "build/report", "app/build/test", "local.properties", ".env", ".codex/log",
            ".gradle/cache", ".kotlin/cache", ".git/config", "private.jks", "agent.log",
            "app/src/.env.local", "app/src/main/assets/debug.KEYSTORE", "app/src/key.properties",
            "app/src/main/test.apk", "gradle/private.pem", "gradle/.gradle/cache", "gradle/build/outputs/cache",
        ):
            path = self.project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"private")
        export_project(self.project, self.archive)
        with ZipFile(self.archive) as archive:
            self.assertEqual(set(archive.namelist()), expected)
            self.assertEqual(archive.getinfo("gradlew").external_attr >> 16 & 0o777, 0o755)
            for name in expected:
                self.assertEqual(archive.read(name), (self.project / name).read_bytes())

    def test_symlink_escape_preserves_existing_download(self):
        self.archive.write_bytes(b"previous")
        secret = self.root / "secret"
        secret.write_bytes(b"private")
        for target in (secret, self.root):
            with self.subTest(target=target):
                link = self.project / "app/src/main/link"
                link.symlink_to(target, target_is_directory=target.is_dir())
                with self.assertRaises(ValueError):
                    export_project(self.project, self.archive)
                self.assertEqual(self.archive.read_bytes(), b"previous")
                link.unlink()

    def test_destination_symlink(self):
        target = self.root / "other"
        self.archive.symlink_to(target)
        with self.assertRaises(ValueError):
            export_project(self.project, self.archive)
        self.assertFalse(target.exists())
