"""Export a generated Android Studio project for download."""

from pathlib import Path
import shutil
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


# Limit traversal to the generator's project layout. Build trees, private
# workspace files and agent logs can be large and may contain local data.
PROJECT_FILES = {
    ".gitignore", "AGENTS.md", "CLAUDE.md", "brief.json", "PLAN.md", "LICENSE", "README.md", "DELIVERY.md",
    "gradlew", "gradlew.bat", "gradle.properties", "settings.gradle.kts",
    "build.gradle.kts", "app/build.gradle.kts", "app/proguard-rules.pro",
}
PRIVATE_NAMES = {
    "local.properties", "secrets.properties", "key.properties",
    "keystore.properties", "signing.properties", "google-services.json",
    "credentials.json", "secrets.json",
}
EXCLUDED_SUFFIXES = (
    ".jks", ".keystore", ".p12", ".pfx", ".pem", ".key", ".pk8", ".env",
    ".apk", ".aab", ".class", ".dex", ".iml", ".log",
)


def _sources(project, directory):
    for path in sorted(directory.iterdir()):
        name = path.name.lower()
        relative = path.relative_to(project).as_posix()
        if path.is_symlink() or "\\" in name or ":" in name:
            raise ValueError(f"Ruta no segura / Unsafe path: {relative}")
        if name.startswith(".") and relative != ".gitignore":
            continue
        if name in PRIVATE_NAMES or name.endswith(EXCLUDED_SUFFIXES):
            continue
        source_tree = relative.startswith(("app/src/", "gradle/"))
        if path.is_dir():
            # A Java package may legitimately contain a segment named build.
            if name == "build" and not any(part in {"java", "kotlin"} for part in path.relative_to(project).parts):
                continue
            if relative in {"app", "app/src", "gradle"} or source_tree:
                yield from _sources(project, path)
        elif path.is_file() and (relative in PROJECT_FILES or source_tree):
            yield path, relative


def export_project(project: Path, destination: Path) -> None:
    """Write a source ZIP with Gradle files at its root, publishing only on success."""
    if project.is_symlink() or destination.is_symlink():
        raise ValueError("Enlace simbólico / Symbolic link")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        archive = Path(temp) / "source.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as output:
            for path, relative in _sources(project, project):
                info = ZipInfo.from_file(path, relative, strict_timestamps=False)
                info.create_system = 3
                info.external_attr = (0o100755 if relative == "gradlew" else 0o100644) << 16
                info.compress_type = ZIP_DEFLATED
                with path.open("rb") as source, output.open(info, "w") as target:
                    shutil.copyfileobj(source, target)
        archive.replace(destination)
