"""Loopback-only UI for the same project generator used from the terminal."""
from __future__ import annotations

import json
import mimetypes
import os
import signal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time

import tg
from tools.export import export_project

UI = tg.ROOT / "tools/designer"
FILES = {
    "source.zip": "source.zip",
    "debug.apk": "project/app/build/outputs/apk/debug/app-debug.apk",
    "unsigned.aab": "project/app/build/outputs/bundle/release/app-release.aab",
    "DELIVERY.md": "project/DELIVERY.md",
}
ID = r"[0-9a-f]{24}"


def page(token="", config=None):
    """Bundle the demos as a single file. Only a live server supplies a session token."""
    html = (UI / "index.html").read_text(encoding="utf-8")
    js = (UI / "games.js").read_text(encoding="utf-8")
    app = (UI / "app.js").read_text(encoding="utf-8")
    data = {"token": token, "config": config, "questions": tg.load(tg.ROOT / "catalog/questions.json")}
    return (html.replace("{{CSS}}", (UI / "style.css").read_text(encoding="utf-8"))
            .replace("{{GAMES}}", js).replace("{{APP}}", app)
            .replace("{{DATA}}", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")))


def capabilities():
    return {"requirements": tg.requirements(),
            "providers": {name: bool(shutil.which(name)) for name in ("claude", "codex")}}


def save(folder, job):
    temp = folder / "job.tmp"
    temp.write_text(tg.dump(job), encoding="utf-8")
    temp.replace(folder / "job.json")


def artifact(folder, name):
    path = folder / FILES[name]
    if path.resolve() != path or not path.is_file():
        raise FileNotFoundError(name)
    return path


class Designer(ThreadingHTTPServer):
    def __init__(self, base, port):
        self.base = Path(base).resolve()
        self.base.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.token = secrets.token_hex(32)
        self.config = capabilities()
        self.busy = threading.Lock()
        self.current = None
        self.process = None
        self.cancelled = threading.Event()
        self.process_lock = threading.Lock()
        super().__init__(("127.0.0.1", port), Handler)
        self.host = f"127.0.0.1:{self.server_port}"
        self.origin = "http://" + self.host

    def folder(self, key):
        path = self.base / key
        if not re.fullmatch(ID, key) or path.is_symlink() or not path.is_dir():
            raise FileNotFoundError(key)
        return path

    def status(self, key):
        job = tg.load(self.folder(key) / "job.json")
        if job["state"] == "running" and self.current != key:
            job.update(state="failed", log="Sesión interrumpida / Session interrupted")
        return job

    def history(self):
        items = []
        for path in self.base.iterdir():
            if not re.fullmatch(ID, path.name):
                continue
            try:
                job = self.status(path.name)
                items.append({k: job[k] for k in ("id", "name", "state", "created", "preset", "provider", "target")})
            except (OSError, KeyError, ValueError):
                continue
        return sorted(items, key=lambda x: x["created"], reverse=True)

    def start_job(self, data):
        if not isinstance(data, dict) or set(data) != {"brief", "target", "provider"}:
            raise ValueError("Solicitud no válida / Invalid request")
        brief = tg.validate(data["brief"])
        provider, target = data["provider"], data["target"]
        if provider not in ("none", "codex", "claude") or target not in ("source", "apk", "bundle"):
            raise ValueError("Opción desconocida / Unknown option")
        if provider != "none" and not self.config["providers"][provider]:
            raise ValueError("Agente no instalado / Agent unavailable")
        if target != "source" and not all(self.config["requirements"].values()):
            raise ValueError("Comprueba JDK y SDK / Check JDK and SDK")
        if not self.busy.acquire(blocking=False):
            raise BlockingIOError
        try:
            key = secrets.token_hex(12)
            folder = self.base / key
            folder.mkdir(mode=0o700)
            (folder / "request.json").write_text(tg.dump(brief), encoding="utf-8")
            job = dict(id=key, name=brief["name"], provider=provider, target=target,
                       location=str(folder / "project"),
                       preset=brief.get("preset", brief["type"]), created=time.time(),
                       state="running", stage="generate", files=[], log="")
            self.cancelled.clear()
            self.current = key
            save(folder, job)
            threading.Thread(target=self.build, args=(folder, job), daemon=False).start()
            return key
        except Exception:
            self.busy.release()
            raise

    def cancel(self, key):
        with self.process_lock:
            if key is None or self.current != key:
                return False
            self.cancelled.set()
            process = self.process
            if process and process.poll() is None:
                if os.name == "nt":
                    subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    try:
                        os.killpg(process.pid, signal.SIGTERM)
                    except ProcessLookupError:
                        pass
            return True

    def build(self, folder, job):
        target, provider = job["target"], job["provider"]
        cmd = [sys.executable, "-X", "utf8", "-u", str(tg.ROOT / "tg.py"), "new" if target == "source" else "run",
               "--brief", str(folder / "request.json"), "--out", str(folder / "project")]
        if provider != "none":
            cmd.append("--" + provider)
        if target == "bundle":
            cmd.append("--bundle")
        try:
            with self.process_lock:
                if self.cancelled.is_set():
                    return
                self.process = subprocess.Popen(
                    cmd, cwd=tg.ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
                    start_new_session=os.name != "nt",
                )
            with self.process as process:
                for line in process.stdout:
                    if line.startswith("IA / AI"):
                        job["stage"] = "implement"
                    if line.startswith(("> Task", "Downloading ", "Starting a Gradle", "Solo plantilla", "Gradle /")):
                        job["stage"] = "build"
                    if line.startswith("Reintento"):
                        job["stage"] = "repair"
                    job["log"] = (job["log"] + line)[-12000:]
                    save(folder, job)
            if process.returncode:
                job["state"] = "failed"
            else:
                job["stage"] = "export"
                save(folder, job)
                export_project(folder / "project", folder / "source.zip")
                expected = ["source.zip"]
                if target != "source":
                    expected.append("debug.apk")
                if target == "bundle":
                    expected.append("unsigned.aab")
                if provider != "none":
                    expected.append("DELIVERY.md")
                for name in expected:
                    artifact(folder, name)
                job.update(state="done", files=expected)
        except Exception as error:
            job.update(state="failed", log=job["log"] + "\n" + str(error))
        finally:
            try:
                with self.process_lock:
                    self.process = self.current = None
                    if self.cancelled.is_set():
                        job.update(state="cancelled", files=[])
                    save(folder, job)
            finally:
                self.busy.release()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def headers_for(self, code, size, mime):
        self.send_response(code)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(size))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
                         "img-src data:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")

    def send(self, code, value, html=False):
        body = (value if html else tg.dump(value)).encode()
        self.headers_for(code, len(body), ("text/html" if html else "application/json") + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def allowed(self):
        if self.headers.get("Host") != self.server.host:
            return False
        if self.headers.get("Origin", self.server.origin) != self.server.origin:
            return False
        if self.headers.get("Sec-Fetch-Site") in ("cross-site", "same-site"):
            return False
        if self.path.startswith("/api/"):
            return self.headers.get("X-TG-Token") == self.server.token
        return True

    def do_GET(self):
        if not self.allowed():
            return self.send(403, {})
        try:
            if self.path == "/":
                return self.send(200, page(self.server.token, self.server.config), html=True)
            if self.path == "/api/jobs":
                return self.send(200, self.server.history())
            if self.path == "/catalog":
                return self.send(200, tg.catalog_page(), html=True)
            if match := re.fullmatch(f"/api/jobs/({ID})", self.path):
                return self.send(200, self.server.status(match[1]))
            if match := re.fullmatch(f"/download/({ID})/([a-zA-Z.]+)", self.path):
                key, name = match.groups()
                if name in FILES and name in self.server.status(key)["files"]:
                    file = artifact(self.server.folder(key), name)
                    with file.open("rb") as stream:
                        self.headers_for(200, file.stat().st_size,
                                         mimetypes.guess_type(name)[0] or "application/octet-stream")
                        self.send_header("Content-Disposition", f'attachment; filename="{name}"')
                        self.end_headers()
                        shutil.copyfileobj(stream, self.wfile)
                    return
        except (FileNotFoundError, ValueError):
            pass
        self.send(404, {})

    def do_POST(self):
        if not self.allowed() or self.headers.get("Origin") != self.server.origin:
            return self.send(403, {})
        if match := re.fullmatch(f"/api/jobs/({ID})/cancel", self.path):
            return self.send(200 if self.server.cancel(match[1]) else 409, {})
        if self.path != "/api/jobs":
            return self.send(404, {})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 300000 or self.headers.get_content_type() != "application/json":
                return self.send(400, {"error": "JSON no válido / Invalid JSON"})
            key = self.server.start_job(json.loads(self.rfile.read(size)))
            self.send(202, {"id": key})
        except (ValueError, RecursionError) as error:
            self.send(400, {"error": str(error)})
        except BlockingIOError:
            self.send(409, {"error": "Otro proyecto en curso / Another project is running"})
        except OSError as error:
            self.send(500, {"error": str(error)})


def make_server(output_path, port):
    return Designer(output_path, port)


def serve(output_path, port):
    if not 0 <= port <= 65535:
        raise ValueError("Puerto no válido / Invalid port")
    with make_server(output_path, port) as server:
        print(f"TotalGame Studio → {server.origin}/\nDirectorio / Directory → {server.base}\nCtrl+C · Salir / Exit", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            server.cancel(server.current)
