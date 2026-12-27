#!/usr/bin/env python3
"""Build the portable download from a finished release archive.

    packaging/portable/build.py RELEASE.tar.gz OUTDIR [--cache DIR] [--offline]

Writes OUTDIR/warframe-tracker-portable-x86_64.tar.gz: the release archive as
it is, plus a folder `runtime/` beside install.sh with its own Python, the
Python packages and tesseract with the data of the eight languages the tool
reads, their versions, checksums and license texts. For systems without pacman, such as atomic ones.

Every version, address and checksum is in sources.toml, the packages with
their hashes in requirements.lock. A download that does not match its checksum
stops the build. So does a binary that no part in the license overview covers,
a part without a license text, a GPL or LGPL part without the address of its
source, and a library in the AppImage that is not the one of the Debian package
named. Downloads and uv's cache stay in --cache (default:
OUTDIR/cache); with --offline nothing is fetched and a filled cache is enough.
Needs uv, tar-capable Python 3.12 or newer and a system that can run the
downloaded Python (x86_64 Linux).
"""
from __future__ import annotations

import argparse
import email.parser
import fnmatch
import glob
import gzip
import hashlib
import io
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE_NAME = "warframe-tracker-portable-x86_64.tar.gz"
#: The top folder of the release archive (make-release.sh).
TOP = "warframe-tracker"


def fail(message: str):
    sys.exit(f"FAIL: {message}")


def step(message: str) -> None:
    print(f"== {message}", flush=True)


def models(sources: dict) -> str:
    """The language models the runtime carries, English first: "eng, deu, ..."."""
    names = [item["name"].removesuffix(".traineddata")
             for item in sources["tessdata"]["files"]]
    return ", ".join(names)


def sha256(path: Path) -> str:
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def fetch(url: str, expected: str, cache: Path, offline: bool) -> Path:
    """The file behind `url`, from the cache or downloaded once; its checksum is
    checked every time."""
    # Named by checksum: two files may share a name, and a changed pin is a new file.
    target = cache / "files" / f"{expected[:16]}-{url.rsplit('/', 1)[-1]}"
    if not target.is_file():
        if offline:
            fail(f"--offline and not in the cache: {url}")
        target.parent.mkdir(parents=True, exist_ok=True)
        print(f"  download {url}", flush=True)
        partial = target.with_suffix(target.suffix + ".part")
        request = urllib.request.Request(url, headers={"User-Agent": "portable-build"})
        with urllib.request.urlopen(request) as answer, open(partial, "wb") as out:
            shutil.copyfileobj(answer, out)
        partial.replace(target)
    found = sha256(target)
    if found != expected:
        target.unlink()
        fail(f"sha256 of {url} is {found}, expected {expected}")
    return target


def run(command: list, **kwargs) -> subprocess.CompletedProcess:
    done = subprocess.run([str(part) for part in command], capture_output=True,
                          text=True, **kwargs)
    if done.returncode != 0:
        fail(f"{command[0]} failed:\n{done.stdout}\n{done.stderr}")
    return done


def clean_env(home: Path) -> dict:
    return {"HOME": str(home), "PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"}


def add_python(sources: dict, runtime: Path, archive: Path) -> Path:
    with tarfile.open(archive) as tar:
        tar.extractall(runtime, filter="tar")
    python = runtime / "python"
    remove_unused(python, sources["python"]["remove"])
    return python


def add_wheels(sources: dict, python: Path, cache: Path, offline: bool) -> None:
    before = set(os.listdir(python / "bin"))
    env = dict(os.environ, UV_CACHE_DIR=str(cache / "uv"), UV_NO_CONFIG="1",
               UV_PYTHON_DOWNLOADS="never")
    command = ["uv", "pip", "install", "--python", python / "bin" / "python3",
               "-r", HERE / sources["wheels"]["lock"], "--require-hashes",
               "--only-binary", ":all:", "--link-mode", "copy",
               "--break-system-packages"]     # the marker is meant for a system's Python
    if offline:
        command.append("--offline")
    run(command, env=env, cwd=tempfile.gettempdir())
    # Command line tools of the packages: nothing uses them, and their first
    # line names the folder this build ran in.
    for name in set(os.listdir(python / "bin")) - before:
        os.unlink(python / "bin" / name)
    # Their entries go too: the hashes there differ from build to build.
    for record in site_packages(python).glob("*.dist-info/RECORD"):
        kept = [line for line in record.read_text().splitlines(keepends=True)
                if not line.startswith("../../../bin/")]
        record.write_text("".join(kept))


def remove_unused(root: Path, patterns: list[str]) -> None:
    """Delete what the patterns name below `root`; one that names nothing stops
    the build, so a list left behind by a version change is noticed."""
    for pattern in patterns:
        found = glob.glob(str(root / pattern))
        if not found:
            fail(f"nothing to remove for {pattern}: see the remove lists in sources.toml")
        for path in found:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)


def add_tesseract(sources: dict, runtime: Path, appimage: Path, scratch: Path) -> None:
    work = scratch / "appimage"
    work.mkdir()
    program = work / "tesseract.AppImage"
    shutil.copy(appimage, program)
    program.chmod(0o755)
    run([program, "--appimage-extract"], cwd=work)
    shutil.copytree(work / "squashfs-root", runtime / "tesseract", symlinks=True)


def site_packages(python: Path) -> Path:
    found = sorted((python / "lib").glob("python3.*/site-packages"))
    if len(found) != 1:
        fail("no single site-packages folder in the downloaded Python")
    return found[0]


def row(part: str, version: str, license_: str, files: list, note: str = "",
        source: list | None = None, covers: list | None = None) -> dict:
    """One part of the license overview."""
    return {"part": part, "version": version, "license": license_, "files": files,
            "note": note, "source": source or [], "covers": covers or []}


def deb_member(package: Path, member: str) -> bytes:
    """One file out of a Debian package: an `ar` archive holding data.tar."""
    data = package.read_bytes()
    at = 8
    while data[:8] == b"!<arch>\n" and at + 60 <= len(data):
        name = data[at:at + 16].decode().strip()
        size = int(data[at + 48:at + 58])
        if name.startswith("data.tar"):
            with tarfile.open(fileobj=io.BytesIO(data[at + 60:at + 60 + size])) as tar:
                for info in tar:
                    if posixpath.normpath(info.name) == member and info.isfile():
                        return tar.extractfile(info).read()
        at += 60 + size + size % 2
    fail(f"no {member} in {package.name}")


def walk_source(archive: Path):
    """(path below the top folder, the reader of its content) of a source archive,
    read once from front to back."""
    with tarfile.open(archive, "r|*") as tar:
        for info in tar:
            if info.isfile():
                yield info.name.partition("/")[2], lambda: tar.extractfile(info).read()


def qt_notices(archive: Path, name: str, shared: dict) -> str:
    """The notices for code of others in one source archive of Qt: every entry of
    every qt_attribution.json, with the texts it names. `shared` collects the
    LICENSES/ texts of the archives read so far: a module of Qt may name a license
    whose text only an earlier one carries."""
    entries, texts = [], {}
    for path, content in walk_source(archive):
        folders = path.split("/")[:-1]
        if "tests" in folders or "examples" in folders:
            continue
        if path.endswith("qt_attribution.json"):
            found = json.loads(content().decode("utf-8"), strict=False)
            entries += [(posixpath.dirname(path), entry) for entry in
                        (found if isinstance(found, list) else [found])]
        elif path.startswith("LICENSES/"):
            texts[path] = content()

    def licensed(entry: dict) -> bool:
        return bool(entry.get("LicenseFile") or entry.get("LicenseFiles"))

    def beside(folder: str, entry: dict) -> list:
        """Where the own license file of an entry that names none would be."""
        if licensed(entry) or not entry.get("Path"):
            return []
        base = posixpath.join(folder, entry["Path"])
        return [posixpath.normpath(posixpath.join(base, f)) for f in ("LICENSE", "COPYING")]

    def named(folder: str, entry: dict) -> list:
        files = entry.get("LicenseFiles") or [entry.get("LicenseFile")]
        files = files + [entry.get("CopyrightFile")]
        return [posixpath.normpath(posixpath.join(folder, f)) for f in files if f]

    shared.update({path: body for path, body in texts.items()
                   if path.startswith("LICENSES/")})
    wanted = {path for folder, entry in entries
              for path in named(folder, entry) + beside(folder, entry)}
    for path, content in walk_source(archive):
        if path in wanted:
            texts[path] = content()

    parts = [f"Notices for code of others in the source of {name}.\n"]
    for folder, entry in sorted(entries, key=lambda e: (e[0], e[1].get("Id", ""))):
        copyright_ = entry.get("Copyright") or ""
        if isinstance(copyright_, list):
            copyright_ = "\n".join(copyright_)
        parts.append("=" * 72 + f"\n{entry.get('Name', folder)} {entry.get('Version', '')}\n"
                     f"License: {entry.get('License') or entry.get('LicenseId', '')}\n"
                     f"{entry.get('Homepage', '')}\n\n{copyright_}\n")
        paths = named(folder, entry) + [p for p in beside(folder, entry) if p in texts]
        if not licensed(entry):
            ids = re.split(r"[()\s]+", entry.get("LicenseId", ""))
            paths += [f"LICENSES/{i}.txt" for i in ids
                      if i and i not in ("AND", "OR", "WITH", "NONE")]
        for path in paths:
            body = texts[path] if path in texts else shared.get(path)
            if body is None:
                fail(f"{name}: no {path} for {entry.get('Name')}")
            parts.append(f"--- {path}\n" + body.decode("utf-8", "replace"))
    if not entries:
        parts.append("None.\n")
    return "\n".join(parts)


def check_libraries(runtime: Path, entry: dict) -> None:
    """The libraries of the AppImage are the files of the Debian package named:
    each holds that file's build ID."""
    for name, build_id in entry["libraries"].items():
        library = runtime / "tesseract" / name
        if not library.is_file() or bytes.fromhex(build_id) not in library.read_bytes():
            fail(f"tesseract/{name} is not the file of {entry['part']} {entry['version']}: "
                 "see the debian entries in sources.toml")


def add_licenses(sources: dict, runtime: Path, cache: Path, offline: bool) -> list[dict]:
    """The license texts, and the rows of the overview."""
    licenses = runtime / "licenses"
    licenses.mkdir()
    rows = []

    def put(name: str, content: bytes) -> str:
        target = licenses / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        return f"licenses/{name}"

    def keep(folder: str, path: Path, name: str) -> str:
        return put(f"{folder}/{name}", path.read_bytes())

    python = runtime / "python"
    library = site_packages(python).parent
    rows.append(row("Python (python-build-standalone)", sources["python"]["version"],
                    sources["python"]["license"],
                    [keep("python", library / "LICENSE.txt", "LICENSE.txt")],
                    covers=sources["python"]["covers"]))

    wheels = sources["wheels"]
    for info in sorted(site_packages(python).glob("*.dist-info")):
        metadata = email.parser.Parser().parsestr(
            (info / "METADATA").read_text(encoding="utf-8"))
        name, version = metadata["Name"], metadata["Version"]
        license_ = metadata.get("License-Expression") or metadata.get("License") or ""
        if not license_:
            fail(f"{name} names no license")
        license_ = license_.strip().splitlines()[0]
        files = []
        for path in sorted(info.rglob("*")):
            inside = path.relative_to(info)
            if path.is_file() and (inside.parts[0] in ("licenses", "sboms")
                                   or inside.name.upper().startswith(("LICENSE", "COPYING",
                                                                      "NOTICE"))):
                files.append(keep(name, path, str(inside)))
        rows.append(row(f"Python package {name}", version, license_, files,
                        source=wheels["source"].get(name), covers=wheels["covers"].get(name)))

    tesseract = sources["tesseract"]
    rows.append(row("tesseract", tesseract["version"], tesseract["license"],
                    [keep("tesseract", runtime / "tesseract" / tesseract["license_file"],
                          "LICENSE")], covers=tesseract["covers"]))
    data = sources["tessdata"]
    rows.append(row(f"tesseract language data ({models(sources)})", data["version"],
                    data["license"],
                    ["licenses/tesseract/LICENSE"], "the same Apache-2.0 text"))

    for entry in sources["license"]:
        files = []
        for item in entry["files"]:
            path = fetch(item["url"], item["sha256"], cache, offline)
            files.append(keep("other", path, item["name"]))
        rows.append(row(entry["part"], entry["version"], entry["license"], files,
                        entry.get("note", ""), entry.get("source"), entry.get("covers")))

    notices, shared = [], {}
    for item in sources["qt_source"]:
        archive = fetch(item["url"], item["sha256"], cache, offline)
        notices.append(put(f"qt/{item['name']}.txt",
                           qt_notices(archive, item["name"], shared).encode()))
    rows.append(row("Code of others inside Qt and PySide6", "as in their sources",
                    "see each notice", notices))

    common = sources["common_licenses"]
    base_files = fetch(common["url"], common["sha256"], cache, offline)
    for name in common["names"]:
        put(f"debian/common/{name}", deb_member(base_files, f"{common['folder']}/{name}"))
    for entry in sources["debian"]:
        package = fetch(entry["url"], entry["sha256"], cache, offline)
        check_libraries(runtime, entry)
        folder = posixpath.basename(posixpath.dirname(entry["copyright"]))
        files = [put(f"debian/{folder}.copyright",
                     deb_member(package, entry["copyright"]))]
        files += [f"licenses/debian/common/{name}" for name in entry.get("common", [])]
        rows.append(row(entry["part"], f"{entry['version']} (Debian 13)", entry["license"],
                        files, entry.get("note", ""), entry["source"],
                        [f"tesseract/{name}" for name in entry["libraries"]]))
    return rows


def check_rows(runtime: Path, rows: list[dict]) -> None:
    """Every part has its texts, and a GPL or LGPL part the address of its source."""
    for part in rows:
        if not part["files"]:
            fail(f"no license text for {part['part']}")
        for name in part["files"]:
            path = runtime / name
            if not path.is_file() or not path.stat().st_size:
                fail(f"{part['part']}: {name} is missing or empty")
        if "GPL" in part["license"] and not part["source"]:
            fail(f"no source address for {part['part']} ({part['license']})")


def check_coverage(runtime: Path, rows: list[dict]) -> None:
    """Every program and library belongs to a part, and every pattern of a part
    still names one. Writes the list to licenses/FILES.txt."""
    binaries = []
    for path in sorted(runtime.rglob("*")):
        if path.is_file() and not path.is_symlink():
            with open(path, "rb") as handle:
                if handle.read(4) == b"\x7fELF":
                    binaries.append(path.relative_to(runtime).as_posix())
    lines, used = [], set()
    for name in binaries:
        owners = []
        for part in rows:
            found = [p for p in part["covers"] if fnmatch.fnmatchcase(name, p)]
            used.update(found)
            if found:
                owners.append(part["part"])
        if not owners:
            fail(f"runtime/{name} belongs to no part of the license overview")
        # The narrower part is listed later: ICU after the package it is in.
        lines.append(f"{name}\t{owners[-1]}")
    for part in rows:
        for pattern in part["covers"]:
            if pattern not in used:
                fail(f"{part['part']}: no binary matches {pattern}")
    (runtime / "licenses" / "FILES.txt").write_text("\n".join(lines) + "\n")


def write_overview(runtime: Path, rows: list[dict]) -> None:
    lines = ["# What this download brings along", "",
             "The program itself is GPL-3.0-or-later (LICENSE, one folder up). These",
             "parts are separate works under their own licenses. Paths are below runtime/.",
             "It uses Qt and PySide6 under the LGPL-3.0; their libraries and the others",
             "are shared files of their own, which you may replace with your own builds.",
             "Which binary belongs to which part: licenses/FILES.txt.",
             "", "| Part | Version | License | Texts |", "| --- | --- | --- | --- |"]
    for part in rows:
        files = part["files"]
        texts = ", ".join(files[:4]) + (f" and {len(files) - 4} more" if len(files) > 4 else "")
        if part["note"]:
            texts += f" ({part['note']})"
        lines.append(f"| {part['part']} | {part['version']} | {part['license']} | {texts} |")
    lines += ["", "## Where the source code is", "",
              "For every part under the GPL or LGPL, and for the other libraries of the",
              "AppImage, the source of the version shipped here is at these addresses, at no",
              "charge. Where a license says \"or later\", this download conveys that part",
              "under version 3, whose terms (GPL-3.0 section 6d) let the source be on",
              "another server than the download.", ""]
    for part in rows:
        if part["source"]:
            lines.append(f"- {part['part']}, {part['version']}:")
            lines += [f"  - {address}" for address in part["source"]]
    (runtime / "LICENSES.md").write_text("\n".join(lines) + "\n")


def write_versions(sources: dict, runtime: Path, release: Path, home: Path) -> str:
    python = runtime / "bin" / "python3"
    modules = run([python, "-c",
                   "import sys, PySide6, numpy, cv2, rapidfuzz, PIL, evdev\n"
                   "import PySide6.QtCore\n"
                   "print('python', sys.version.split()[0])\n"
                   "print('PySide6', PySide6.__version__)\n"
                   "print('Qt', PySide6.QtCore.qVersion())\n"
                   "print('numpy', numpy.__version__)\n"
                   "print('cv2', cv2.__version__)\n"
                   "print('rapidfuzz', rapidfuzz.__version__)\n"
                   "print('Pillow', PIL.__version__)"],
                  env=clean_env(home)).stdout
    tesseract = run([runtime / "bin" / "tesseract", "--version"], env=clean_env(home))
    listed = run([runtime / "bin" / "tesseract", "--list-langs"], env=clean_env(home))
    languages = sorted(listed.stdout.split("\n")[1:])
    languages = [language for language in languages if language]
    wanted = sorted(item["name"].removesuffix(".traineddata")
                    for item in sources["tessdata"]["files"])
    if languages != wanted:
        fail(f"tesseract lists the languages {languages}, not {wanted}")
    first = (tesseract.stdout or tesseract.stderr).splitlines()[0]
    if first.split()[-1].lstrip("v") != sources["tesseract"]["version"]:
        fail(f"tesseract calls itself {first!r}")
    leptonica = f"leptonica-{sources['tesseract']['leptonica']}"
    if leptonica not in (tesseract.stdout or tesseract.stderr).split():
        fail(f"tesseract was not built with {leptonica}: see sources.toml")
    text = (modules + f"{first}\ntessdata {sources['tessdata']['version']} ({models(sources)})\n"
            f"needs x86_64 and glibc {sources['target']['min_glibc']} or newer\n"
            f"built from {release.name} sha256={sha256(release)}\n")
    (runtime / "VERSIONS.txt").write_text(text)
    return text


def write_checksums(runtime: Path) -> None:
    """`sha256sum -c SHA256SUMS`, run inside runtime/; links are not listed."""
    lines = [f"{sha256(path)}  {path.relative_to(runtime).as_posix()}"
             for path in sorted(runtime.rglob("*"))
             if path.is_file() and not path.is_symlink()]
    (runtime / "SHA256SUMS").write_text("\n".join(lines) + "\n")


def check_no_local_paths(runtime: Path, scratch: Path) -> None:
    """Nothing of the machine this was built on may be in the download."""
    wanted = [str(scratch).encode(), os.path.expanduser("~").encode() + b"/"]
    for path in runtime.rglob("*"):
        if path.is_symlink():
            if os.path.isabs(os.readlink(path)):
                fail(f"absolute link: {path.relative_to(runtime)} -> {os.readlink(path)}")
        elif path.is_file():
            data = path.read_bytes()
            for needle in wanted:
                if needle in data:
                    fail(f"a path of this machine is in runtime/{path.relative_to(runtime)}")


def pack(tree: Path, target: Path, stamp: int) -> None:
    """A tar.gz of `tree` that depends on its content only: sorted, no owner,
    one time for everything the build added."""
    def normalise(info: tarfile.TarInfo) -> tarfile.TarInfo:
        info.uid = info.gid = 0
        info.uname = info.gname = ""
        info.mtime = stamp
        return info

    partial = target.with_name(target.name + ".part")
    with open(partial, "wb") as raw, \
            gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0,
                          compresslevel=6) as zipped, \
            tarfile.open(fileobj=zipped, mode="w", format=tarfile.GNU_FORMAT) as tar:
        tar.add(tree, arcname=tree.name, recursive=False, filter=normalise)
        for path in sorted(tree.rglob("*")):
            tar.add(path, arcname=f"{tree.name}/{path.relative_to(tree).as_posix()}",
                    recursive=False, filter=normalise)
    partial.replace(target)


def build(release: Path, out: Path, cache: Path, offline: bool) -> Path:
    with open(HERE / "sources.toml", "rb") as handle:
        sources = tomllib.load(handle)
    out.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)

    step("Downloads")
    python_archive = fetch(sources["python"]["url"], sources["python"]["sha256"],
                           cache, offline)
    appimage = fetch(sources["tesseract"]["url"], sources["tesseract"]["sha256"],
                     cache, offline)
    languages = [(item["name"], fetch(item["url"], item["sha256"], cache, offline))
                 for item in sources["tessdata"]["files"]]

    # Beside the target, not in /tmp: several hundred MB.
    with tempfile.TemporaryDirectory(prefix="build-", dir=out) as temporary:
        scratch = Path(temporary).resolve()
        home = scratch / "home"
        home.mkdir()

        step("Release archive")
        with tarfile.open(release) as tar:
            stamp = int(max(member.mtime for member in tar.getmembers()))
            tar.extractall(scratch / "tree", filter="data")
        tree = scratch / "tree" / TOP
        if not (tree / "install.sh").is_file():
            fail(f"{release.name} holds no {TOP}/install.sh")
        runtime = tree / "runtime"
        if runtime.exists():
            fail(f"{release.name} has a runtime/ already")
        runtime.mkdir()

        step("Python")
        python = add_python(sources, runtime, python_archive)
        step("Python packages")
        add_wheels(sources, python, cache, offline)
        remove_unused(site_packages(python), sources["wheels"]["remove"])
        step("tesseract")
        add_tesseract(sources, runtime, appimage, scratch)
        (runtime / "tessdata").mkdir()
        for name, path in languages:
            shutil.copy(path, runtime / "tessdata" / name)
        shutil.copytree(HERE / "runtime-bin", runtime / "bin")
        for path in (runtime / "bin").iterdir():
            path.chmod(0o755)

        step("Compile")
        # Without the build folder in the file names; `unchecked-hash` does not
        # depend on file times.
        run([python / "bin" / "python3", "-I", "-m", "compileall", "-q", "-f", "-j", "0",
             "--invalidation-mode", "unchecked-hash", "-s", runtime, "-p", "runtime",
             "-x", r"\.tmpl\.py$",           # templates of PySide6, not Python
             python / "lib"], env={"HOME": str(home), "PATH": "/usr/bin:/bin"})

        step("License texts")
        rows = add_licenses(sources, runtime, cache, offline)
        check_rows(runtime, rows)
        check_coverage(runtime, rows)
        write_overview(runtime, rows)

        step("Check")
        print(write_versions(sources, runtime, release, home), end="")
        write_checksums(runtime)
        check_no_local_paths(runtime, scratch)

        step("Pack")
        target = out / ARCHIVE_NAME
        pack(tree, target, stamp)
        unpacked = sum(path.lstat().st_size for path in tree.rglob("*")
                       if path.is_file() and not path.is_symlink())
    print(f"{target}\n  {target.stat().st_size / 1e6:.0f} MB packed, "
          f"{unpacked / 1e6:.0f} MB unpacked\n  sha256 {sha256(target)}")
    return target


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("release", type=Path, help="the release archive (.tar.gz)")
    parser.add_argument("out", type=Path, help="folder the portable archive is written to")
    parser.add_argument("--cache", type=Path, help="downloads and uv cache (default: OUT/cache)")
    parser.add_argument("--offline", action="store_true", help="download nothing")
    args = parser.parse_args(argv)
    if not args.release.is_file():
        fail(f"no such file: {args.release}")
    out = args.out.resolve()
    build(args.release.resolve(), out, (args.cache or out / "cache").resolve(), args.offline)
    return 0


if __name__ == "__main__":
    sys.exit(main())
