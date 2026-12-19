from http.client import HTTPConnection
from io import BytesIO
import json
from pathlib import Path
import tempfile
from threading import Thread
import time
import unittest
from zipfile import ZipFile

import tg
from tools.designer_server import make_server, page


class DesignerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        server = make_server(Path(temp.name), 0)
        self.addCleanup(server.server_close)
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02})
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.shutdown)
        self.port = server.server_port
        self.headers = {
            "Origin": f"http://127.0.0.1:{self.port}",
            "X-TG-Token": server.token,
            "Content-Type": "application/json",
        }
        self.job = {
            "brief": tg.load(tg.ROOT / "examples/game.json"),
            "provider": "none",
            "target": "source",
        }

    def request(self, method, path, payload=None):
        connection = HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            body = json.dumps(payload) if payload is not None else None
            connection.request(method, path, body, self.headers)
            response = connection.getresponse()
            return response.status, response.read()
        finally:
            connection.close()

    def test_source_download(self):
        status, body = self.request("POST", "/api/jobs", self.job)
        self.assertEqual(status, 202, body)
        job_id = json.loads(body)["id"]
        self.assertRegex(job_id, r"^[0-9a-f]+$")
        deadline = time.monotonic() + 10
        while True:
            status, body = self.request("GET", f"/api/jobs/{job_id}")
            self.assertEqual(status, 200, body)
            state = json.loads(body)["state"]
            if state == "done":
                break
            self.assertEqual(state, "running", body)
            self.assertLess(time.monotonic(), deadline, body)
            time.sleep(0.05)

        status, body = self.request("GET", f"/download/{job_id}/source.zip")
        self.assertEqual(status, 200)
        with ZipFile(BytesIO(body)) as archive:
            self.assertIsNone(archive.testzip())
            self.assertIn("app/src/main/AndroidManifest.xml", archive.namelist())
            self.assertIn("gradlew", archive.namelist())
            brief = json.loads(archive.read("brief.json"))
            self.assertEqual(brief["package"], self.job["brief"]["package"])

    def test_bad_host(self):
        self.headers["Host"] = f"example.org:{self.port}"
        status, _ = self.request("POST", "/api/jobs", self.job)
        self.assertIn(status, (400, 403, 421))

    def test_cross_origin(self):
        self.headers["Origin"] = "https://example.org"
        status, _ = self.request("POST", "/api/jobs", self.job)
        self.assertEqual(status, 403)

    def test_missing_token(self):
        del self.headers["X-TG-Token"]
        status, _ = self.request("POST", "/api/jobs", self.job)
        self.assertIn(status, (401, 403))

    def test_invalid_jobs(self):
        for change in ({"provider": "unknown"}, {"brief": {"type": "invalid"}}):
            with self.subTest(change=change):
                status, _ = self.request("POST", "/api/jobs", {**self.job, **change})
                self.assertIn(status, (400, 422))

    def test_designer_and_export_are_distinct(self):
        status, content = self.request("GET", "/")
        self.assertEqual(status, 200)
        token = self.headers["X-TG-Token"]
        self.assertIn(token, content.decode())
        offline = page()
        self.assertNotIn(token, offline)
        self.assertIn('"token": ""', offline)
        for markup in (offline, content.decode()):
            self.assertIn("function mountGame", markup)
            self.assertNotIn("{{GAMES}}", markup)
            self.assertNotIn("{{APP}}", markup)
            self.assertNotIn("<script src=", markup)
            for preset in ("game", "memory", "app"):
                self.assertIn(f'data-preset="{preset}"', markup)

    def test_catalog_route(self):
        status, content = self.request("GET", "/catalog")
        self.assertEqual(status, 200)
        self.assertIn("godotengine/godot", content.decode())

    def test_no_download_outside_completed_job(self):
        status, _ = self.request("GET", "/download/" + "a" * 24 + "/source.zip")
        self.assertEqual(status, 404)
        status, _ = self.request("GET", "/download/../request.json")
        self.assertEqual(status, 404)
