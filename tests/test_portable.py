#!/usr/bin/env python3
"""The portable download: the one that brings its own Python and tesseract.

Its detection, the answers that differ there (package hints, the input group
command, the program's parts), the starters in packaging/portable/runtime-bin
and what of packaging/portable/build.py needs no download. No network, no built
archive, no user's config; the repository gets no `runtime/` folder: the tests
point `portable.RUNTIME` at a scratch one. The installer and the Setup card are
checked by test_ui_smoke.py.
"""
import contextlib
import importlib.util
import io
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib

import pin_language  # noqa: E402,F401  the interface in English
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from wft import doctor, gamelang, portable, readiness  # noqa: E402
from wft.ocr import engine  # noqa: E402

PORTABLE = ROOT / "packaging" / "portable"
problems: list[str] = []


def expect(label, got, want):
    if got != want:
        problems.append(f"{label}: got {got!r}, wanted {want!r}")


@contextlib.contextmanager
def patched(obj, name, value):
    old = getattr(obj, name)
    setattr(obj, name, value)
    try:
        yield
    finally:
        setattr(obj, name, old)


@contextlib.contextmanager
def as_portable(value=True):
    with patched(portable, "active", lambda: value):
        yield


def done(stdout="", code=0):
    return subprocess.CompletedProcess([], code, stdout, "")


# -- detection ---------------------------------------------------------------

def check_detection():
    expect("the repository is not the portable download",
           (portable.RUNTIME, portable.active()), (ROOT / "runtime", False))
    with tempfile.TemporaryDirectory() as tmp:
        runtime = pathlib.Path(tmp) / "runtime"
        with patched(portable, "RUNTIME", runtime):
            runtime.mkdir()
            expect("an empty runtime folder is not enough", portable.active(), False)
            (runtime / "python").mkdir()
            expect("runtime/python makes it portable", portable.active(), True)


def check_hints():
    with as_portable(False):
        expect("package hint", portable.package_hint("tesseract"), "package tesseract")
        expect("system hint", portable.system_hint("xdotool"), "package xdotool")
    with as_portable():
        expect("package hint, portable", portable.package_hint("tesseract"),
               "part of this download: unpack the archive again")
        expect("system hint, portable", portable.system_hint("xdotool"),
               "'xdotool' of your system, not part of this download")


def check_input_group_command():
    with patched(readiness.shutil, "which", lambda name: None):
        expect("without ujust", readiness.input_group_command("tester"),
               "sudo usermod -aG input tester")
    with patched(readiness.shutil, "which",
                 lambda name: "/usr/bin/ujust" if name == "ujust" else None):
        expect("with ujust", readiness.input_group_command("tester"),
               "ujust add-user-to-input-group add")


# -- the program's parts -----------------------------------------------------

def check_program_check():
    scenes = [
        ("all there", [("OK", "a", "1")], [("INFO", "b", "optional")], [("OK", "c", "")],
         ("ok", True, "all parts present")),
        ("only warnings", [("OK", "a", "1")], [("WARN", "xprop", "not found")],
         [("INFO", "c", "")], ("limited", False, "xprop: not found")),
        ("one failure", [("FAIL", "module cv2", "not importable")],
         [("WARN", "xprop", "not found")], [("OK", "c", "")],
         ("broken", False, "module cv2: not importable; xprop: not found")),
    ]
    try:
        for label, modules, tools, libraries, want in scenes:
            readiness.program_check.cache_clear()
            with patched(readiness, "module_parts", lambda: modules), \
                    patched(readiness, "tool_parts", lambda: tools), \
                    patched(readiness, "library_parts", lambda: libraries):
                check = readiness.program_check()
            expect(f"program check, {label}", (check.state, check.ok, check.detail), want)
            expect(f"program check, {label}: parts kept",
                   check.info["parts"], modules + tools + libraries)
    finally:
        readiness.program_check.cache_clear()


def check_doctor_asks_no_package_manager():
    def no_run(command, *_args, **_kwargs):
        problems.append(f"portable doctor ran {command}")
        return None

    parts = [("OK", "libX11", "stand-in")]
    with as_portable(), patched(readiness, "library_parts", lambda: parts), \
            patched(doctor.shutil, "which", lambda name: f"/usr/bin/{name}"), \
            patched(doctor, "_run", no_run):
        expect("doctor packages, portable", doctor.check_packages(), parts)


def check_library_parts():
    with tempfile.TemporaryDirectory() as tmp:
        package = pathlib.Path(tmp) / "PySide6"
        plugins = package / "Qt" / "plugins" / "platforms"
        plugins.mkdir(parents=True)
        for name in ("libqxcb.so", "libqwayland.so"):
            (plugins / name).write_bytes(b"")

        class Spec:
            origin = str(package / "__init__.py")

        def ldd(command, *_args, **_kwargs):
            if command[0] == "ldd" and command[1].endswith("libqxcb.so"):
                return done("\tlibc.so.6 => /usr/lib/libc.so.6 (0x1)\n"
                            "\tlibxcb-cursor.so.0 => not found\n")
            return done("\tlibc.so.6 => /usr/lib/libc.so.6 (0x1)\n")

        def lines(run):
            with patched(readiness.importlib.util, "find_spec", lambda name: Spec), \
                    patched(readiness, "_run", run):
                return {name: (level, detail)
                        for level, name, detail in readiness.library_parts()}

        found = lines(ldd)
        level, detail = found["Qt on X11"]
        expect("a missing library is a warning", level, "WARN")
        if "libxcb-cursor.so.0" not in detail or "libc.so.6" in detail:
            problems.append(f"the missing library is not named alone: {detail!r}")
        expect("a complete plugin is fine", found["Qt on Wayland"][0], "OK")
        found = lines(lambda *_args, **_kwargs: None)
        expect("without ldd nothing is claimed",
               (found["Qt on X11"][0], found["Qt on Wayland"][0]), ("INFO", "INFO"))


def check_messages_name_no_package():
    def german():
        with patched(gamelang.shutil, "which", lambda name: "tesseract"), \
                patched(gamelang.subprocess, "run",
                        lambda *a, **k: done("List of languages:\neng\n")):
            return gamelang.ocr_problem("de") or ""

    def no_backend():
        with patched(engine, "_BACKEND", "none"):
            try:
                engine.Engine()
            except engine.OcrUnavailable as exc:
                return str(exc)
        return ""

    with as_portable(False):
        for label, text in (("German data", german()), ("no tesseract", no_backend())):
            if "tesseract-data-" not in text:
                problems.append(f"{label}: a normal install is not told the package: {text!r}")
    with as_portable():
        for label, text in (("German data", german()), ("no tesseract", no_backend())):
            if "unpack the archive again" not in text or re.search(
                    r"package|tesseract-data|pacman", text):
                problems.append(f"{label}, portable: {text!r}")


# -- the starters ------------------------------------------------------------

#: The variables of a shell that must not reach the bundled Python.
HOSTILE = ("PYTHONHOME", "PYTHONPATH", "PYTHONSTARTUP", "PYTHONUSERBASE",
           "PYTHONPLATLIBDIR", "PYTHONEXECUTABLE", "LD_LIBRARY_PATH",
           "QT_PLUGIN_PATH", "QT_QPA_PLATFORM_PLUGIN_PATH", "QML_IMPORT_PATH",
           "QML2_IMPORT_PATH")


def check_starters():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp).resolve()
        tree = tmp / "a folder"
        runtime = tree / "runtime"
        shutil.copytree(PORTABLE / "runtime-bin", runtime / "bin")
        (runtime / "python" / "bin").mkdir(parents=True)
        (runtime / "tesseract").mkdir()
        # Stand-ins that say what reached them.
        show = "".join(f'echo "{name}=${{{name}-unset}}"\n'
                       for name in HOSTILE + ("PYTHONNOUSERSITE", "PATH", "TESSDATA_PREFIX"))
        stub = '#!/bin/sh\nfor a in "$@"; do echo "arg=$a"; done\n' + show
        for path in (runtime / "python" / "bin" / "python3", runtime / "tesseract" / "AppRun"):
            path.write_text(stub)
            path.chmod(0o755)
        env = {"PATH": "/usr/bin:/bin", "HOME": str(tmp)}
        env.update({name: "/hostile" for name in HOSTILE})

        def run(name, *args):
            done_ = subprocess.run([str(runtime / "bin" / name), *args], env=env,
                                   cwd=tmp, capture_output=True, text=True, timeout=20)
            lines = done_.stdout.splitlines()
            values = dict(line.split("=", 1) for line in lines if not line.startswith("arg="))
            return ([line[4:] for line in lines if line.startswith("arg=")], values,
                    done_.returncode)

        for name in ("python3", "wf", "wf-gui"):
            args, values, code = run(name, "two words")
            want = ["two words"] if name == "python3" else \
                [str(tree / "bin" / name), "two words"]
            expect(f"starter {name}: arguments", (code, args), (0, want))
            leaked = [v for v in HOSTILE if values.get(v) != "unset"]
            expect(f"starter {name}: nothing foreign gets through", leaked, [])
            expect(f"starter {name}: no packages of the home folder",
                   values.get("PYTHONNOUSERSITE"), "1")
            expect(f"starter {name}: bundled tools first",
                   values.get("PATH", "").split(":")[0], str(runtime / "bin"))
        args, values, code = run("tesseract", "in", "out put")
        expect("tesseract wrapper: arguments", (code, args), (0, ["in", "out put"]))
        expect("tesseract wrapper: the bundled data",
               values.get("TESSDATA_PREFIX"), str(runtime / "tessdata"))


# -- the build script and its sources ----------------------------------------

def pins(text):
    """name -> (version, number of hashes) of a requirements file."""
    found, current = {}, None
    for line in text.splitlines():
        match = re.match(r"([A-Za-z0-9_.-]+)==([^\s\\]+)", line)
        if match:
            current = match[1].lower()
            found[current] = [match[2], 0]
        if current and re.search(r"--hash=sha256:[0-9a-f]{64}\b", line):
            found[current][1] += 1
    return {name: tuple(value) for name, value in found.items()}


def check_sources():
    sources = tomllib.loads((PORTABLE / "sources.toml").read_text())
    wanted = pins((PORTABLE / "requirements.in").read_text())
    locked = pins((PORTABLE / sources["wheels"]["lock"]).read_text())
    for name, (version, _) in wanted.items():
        expect(f"lock holds {name}", locked.get(name, ("missing",))[0], version)
    expect("every locked package is asked for", sorted(set(locked) - set(wanted)), [])
    expect("every locked package has a hash",
           [name for name, (_, hashes) in locked.items() if not hashes], [])
    downloads = [("python", sources["python"]), ("tesseract", sources["tesseract"])]
    downloads += [(item["name"], item) for item in sources["tessdata"]["files"]]
    downloads += [(item["name"], item) for entry in sources["license"]
                  for item in entry.get("files", [])]
    expect("every download has a checksum",
           [name for name, item in downloads
            if not re.fullmatch(r"[0-9a-f]{64}", item.get("sha256", ""))], [])
    # One model for each language of the game the tracker reads, and no other.
    from wft import gamelang
    read = sorted({f"{model}.traineddata" for entry in gamelang.LANGUAGES.values()
                   for model in entry.tesseract.split("+")})
    expect("language data", sorted(i["name"] for i in sources["tessdata"]["files"]), read)
    expect("language data, German and English among it",
           [name for name in ("deu.traineddata", "eng.traineddata") if name not in read], [])
    for part in ("python", "tesseract"):
        if sources[part]["version"] not in sources[part]["url"]:
            problems.append(f"sources: the {part} address is not of the version named")


def load_build():
    spec = importlib.util.spec_from_file_location("portable_build", PORTABLE / "build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_downloads():
    build = load_build()

    def no_network(*_args, **_kwargs):
        raise OSError("the test fetched something")

    def attempt(*args):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                build.fetch(*args)
        except SystemExit as exc:
            return str(exc)
        except OSError as exc:
            return repr(exc)
        return ""

    with tempfile.TemporaryDirectory() as tmp, \
            patched(build.urllib.request, "urlopen", no_network):
        cache = pathlib.Path(tmp)
        url, digest = "https://example.invalid/part.tar.gz", "0" * 64
        said = attempt(url, digest, cache, True)
        if "--offline and not in the cache" not in said or url not in said:
            problems.append(f"build --offline with an empty cache: {said!r}")
        target = cache / "files" / f"{digest[:16]}-part.tar.gz"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"something else")
        said = attempt(url, digest, cache, True)
        if "expected " + digest not in said or target.exists():
            problems.append(f"build: a wrong checksum is taken ({said!r}, "
                            f"file kept: {target.exists()})")
        # The same through the command line: it stops before anything is built.
        release = cache / "release.tar.gz"
        release.write_bytes(b"")
        ran = subprocess.run(
            [sys.executable, str(PORTABLE / "build.py"), str(release),
             str(cache / "out"), "--cache", str(cache / "none"), "--offline"],
            capture_output=True, text=True, timeout=60)
        if ran.returncode == 0 or "--offline and not in the cache" not in ran.stderr \
                or list((cache / "out").glob("*.tar.gz")):
            problems.append(f"build.py --offline: exit {ran.returncode}, {ran.stderr[-200:]!r}")


# -- the license texts and the sources -----------------------------------------

def said(function, *args):
    """What stops the build in this call; "" if nothing does."""
    try:
        function(*args)
    except SystemExit as exc:
        return str(exc)
    return ""


def stops(label, function, args, words):
    message = said(function, *args)
    if words not in message:
        problems.append(f"{label}: wanted a stop saying {words!r}, got {message!r}")


def license_entries(sources):
    return sources["license"] + sources["debian"]


def check_license_entries():
    text = (PORTABLE / "sources.toml").read_text()
    sources = tomllib.loads(text)
    expect("no part is left without its text", "not included" in text, False)
    expect("every part has a text",
           [e["part"] for e in sources["license"] if not e.get("files")]
           + [e["part"] for e in sources["debian"]
              if not e.get("copyright", "").endswith("/copyright")], [])
    pinned = sources["debian"] + sources["qt_source"] + [sources["common_licenses"]]
    expect("every package and source archive has a checksum",
           [e["url"] for e in pinned
            if not re.fullmatch(r"[0-9a-f]{64}", e.get("sha256", ""))], [])
    expect("every full text pointed to is taken along",
           sorted({n for e in sources["debian"] for n in e.get("common", [])}
                  - set(sources["common_licenses"]["names"])), [])
    for entry in sources["debian"]:
        if "GPL" in entry["license"] and not any("GPL" in n for n in entry.get("common", [])):
            problems.append(f"sources: no GPL or LGPL text for {entry['part']}")
        if not all(re.fullmatch(r"[0-9a-f]{40}", i) for i in entry["libraries"].values()):
            problems.append(f"sources: a build ID of {entry['part']} is none")
    copyleft = [(e["part"], e.get("source", [])) for e in license_entries(sources)
                if "GPL" in e["license"]]
    copyleft += [(name, sources["wheels"]["source"].get(name, []))
                 for name in ("PySide6_Essentials", "shiboken6")]
    expect("every GPL and LGPL part names its source",
           [part for part, addresses in copyleft
            if not addresses or not all(a.startswith("https://") for a in addresses)], [])
    expect("leptonica's text is of the version built in",
           [e["version"] for e in sources["license"] if e["part"] == "leptonica"],
           [sources["tesseract"]["leptonica"]])
    expect("Berkeley DB (AGPL) stays out",
           any(p.endswith("lib-dynload/_dbm*") for p in sources["python"]["remove"]), True)


def check_source_section():
    build = load_build()
    sources = tomllib.loads((PORTABLE / "sources.toml").read_text())
    rows = [build.row(e["part"], e["version"], e["license"], ["licenses/x"],
                      source=e.get("source")) for e in license_entries(sources)]
    with tempfile.TemporaryDirectory() as tmp:
        build.write_overview(pathlib.Path(tmp), rows)
        written = (pathlib.Path(tmp) / "LICENSES.md").read_text()
    section = written.partition("## Where the source code is")[2]
    for entry in license_entries(sources):
        if "GPL" not in entry["license"]:
            continue
        if f"- {entry['part']}, {entry['version']}:" not in section \
                or not all(a in section for a in entry["source"]):
            problems.append(f"LICENSES.md: no source for {entry['part']}")


def check_rows_and_coverage():
    build = load_build()
    with tempfile.TemporaryDirectory() as tmp:
        runtime = pathlib.Path(tmp)
        (runtime / "licenses").mkdir()
        (runtime / "licenses" / "text").write_text("words")
        (runtime / "licenses" / "empty").write_text("")
        (runtime / "lib").mkdir()
        (runtime / "lib" / "a.so").write_bytes(b"\x7fELF" + bytes.fromhex("ab" * 20))
        (runtime / "lib" / "script").write_text("#!/bin/sh\n")

        def part(files=("licenses/text",), license_="MIT", **more):
            return build.row("a part", "1", license_, list(files), **more)

        check = build.check_rows
        expect("a whole row passes", said(check, runtime, [part()]), "")
        expect("GPL with a source passes",
               said(check, runtime, [part(license_="GPL-2.0-or-later",
                                          source=["https://x"])]), "")
        stops("a row without a text", check, (runtime, [part(files=())]),
              "no license text")
        stops("a text that is not there", check,
              (runtime, [part(files=("licenses/gone",))]), "missing or empty")
        stops("an empty text", check, (runtime, [part(files=("licenses/empty",))]),
              "missing or empty")
        stops("LGPL without a source", check,
              (runtime, [part(license_="LGPL-2.1-or-later")]), "no source address")

        cover = build.check_coverage
        stops("a binary of no part", cover, (runtime, [part()]), "belongs to no part")
        stops("a pattern that matches nothing", cover,
              (runtime, [part(covers=["lib/*", "gone/*"])]), "no binary matches gone/*")
        expect("a covered binary passes", said(cover, runtime, [part(covers=["lib/*"])]), "")
        expect("the list of binaries",
               (runtime / "licenses" / "FILES.txt").read_text(), "lib/a.so\ta part\n")

        entry = {"part": "a part", "version": "1",
                 "libraries": {"lib/a.so": "ab" * 20}}
        (runtime / "tesseract").mkdir()
        shutil.copytree(runtime / "lib", runtime / "tesseract" / "lib")
        expect("the named Debian file passes",
               said(build.check_libraries, runtime, entry), "")
        entry["libraries"]["lib/a.so"] = "cd" * 20
        stops("another build of the library", build.check_libraries, (runtime, entry),
              "is not the file of")


def tar_of(files, mode):
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode=mode) as tar:
        for name, content in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(content)
            tar.addfile(info, io.BytesIO(content))
    return raw.getvalue()


def check_archive_readers():
    build = load_build()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        members = [("debian-binary", b"2.0\n"),
                   ("data.tar.xz", tar_of({"./usr/share/doc/a/copyright": b"mine"}, "w:xz"))]
        package = tmp / "a.deb"
        package.write_bytes(b"!<arch>\n" + b"".join(
            f"{name:<16}{0:<12}{0:<6}{0:<6}{100644:<8}{len(body):<10}`\n".encode()
            + body + b"\n" * (len(body) % 2) for name, body in members))
        expect("a file out of a Debian package",
               build.deb_member(package, "usr/share/doc/a/copyright"), b"mine")
        stops("a file that is not in it", build.deb_member, (package, "usr/none"),
              "no usr/none")

        def archive(extra):
            files = {"q/src/3rdparty/x/qt_attribution.json":
                     b'[{"Id": "x", "Name": "Lib X", "LicenseFile": "COPYING",'
                     b' "Copyright": ["(c) X"]}, {"Id": "y", "Name": "Lib Y",'
                     b' "LicenseId": "MIT AND Zlib"}]',
                     "q/src/3rdparty/x/COPYING": b"the X license",
                     "q/LICENSES/MIT.txt": b"the MIT license",
                     "q/LICENSES/Zlib.txt": b"the Zlib license",
                     "q/tests/qt_attribution.json": b"not json"}
            for name in extra:
                del files[name]
            path = tmp / "q.tar.xz"
            path.write_bytes(tar_of(files, "w:xz"))
            return path

        notices = build.qt_notices(archive([]), "q", {})
        for wanted in ("Lib X", "(c) X", "the X license", "Lib Y", "the MIT license",
                       "the Zlib license"):
            if wanted not in notices:
                problems.append(f"Qt notices: {wanted!r} is missing")
        stops("a named text that is not there", build.qt_notices,
              (archive(["q/src/3rdparty/x/COPYING"]), "q", {}),
              "no src/3rdparty/x/COPYING")
        shared = {}
        build.qt_notices(archive([]), "q", shared)
        later = build.qt_notices(archive(["q/LICENSES/MIT.txt"]), "r", shared)
        expect("a text only an earlier archive carries", "the MIT license" in later, True)


def main() -> int:
    os.environ["XDG_CONFIG_HOME"] = tempfile.mkdtemp(prefix="wft-config-")
    checks = [check_detection, check_hints, check_input_group_command,
              check_program_check, check_doctor_asks_no_package_manager,
              check_library_parts, check_messages_name_no_package]
    if PORTABLE.is_dir():
        checks += [check_starters, check_sources, check_downloads,
                   check_license_entries, check_source_section,
                   check_rows_and_coverage, check_archive_readers]
    else:
        print("SKIPPED: the starters and the build script: no packaging/portable here")
    try:
        for check in checks:
            check()
    finally:
        shutil.rmtree(os.environ["XDG_CONFIG_HOME"], ignore_errors=True)
    for problem in problems:
        print("   ", problem)
    print("FAILED" if problems else "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
